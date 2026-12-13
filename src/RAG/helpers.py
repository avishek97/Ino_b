
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import OpenAI
import base64
from dotenv import load_dotenv
import os
from src.websocket_manager import manager

load_dotenv()

client = OpenAI()

async def extract_text_chunks(pdf, userId):
    documents = []
    await manager.send(userId, {"status":"IN_PROGRESS","message": "Chunk it", "Progress": 30})
    for page_index, page in enumerate(pdf):
        text = page.get_text("text")
        if text.strip():
            documents.append(
                Document(page_content=text, metadata={"page": page_index+1, 'type': 'text', "user_id": userId})
            )
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunk = splitter.split_documents(documents)
    return chunk

async def extract_images(pdf,user_id):
    image_data = []
    await manager.send(user_id, {"status":"IN_PROGRESS","message": "Extracting the Image", "Progress": 40})
    for page_index, page in enumerate(pdf):
        image = page.get_images()
        for img_index, img in enumerate(image):
            xref = img[0]
            base_image = pdf.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image['ext']

            image_path = (f"extracted_image/page/{user_id}/{page_index+1}_"f"{img_index+1}.{image_ext}")
            os.makedirs(os.path.dirname(image_path), exist_ok=True)

            with open(image_path, 'wb') as file:
                file.write(image_bytes)
            image_data.append({
                "page": page_index+1,
                "image_path": image_path
            })
    return image_data

def image_to_description(image_path):
    with open(image_path, 'rb') as file:
        image_bytes = file.read()
    base64_image = base64.b64encode(
        image_bytes
    ).decode("utf-8")
    
    response = client.responses.create(
        model='gpt-4.1-mini',
        input=[{
            # TODO: Dynamic User allocation
            "role": 'user',
            "content": [
                {
                    "type": "input_text",
                    "text": """
                    Describe this image in detail.

                    Explain:
                    1. What is present in the image?
                    2. Important objects and labels.
                    3. Any diagrams, charts or relationships.
                    4. Important information that could
                       help answer questions about this image.
                    """
                },
                {
                    "type": "input_image",
                    "image_url": (
                        f"data:image/jpeg;base64,{base64_image}"
                    )
                }
            ]
        }]
    )
    return response.output_text

async def create_image_document(image_data, userId):
    document = []
    await manager.send(userId, {"status":"IN_PROGRESS","message": "Image information", "Progress": 50})
    for img in enumerate(image_data):
        path = img[1]
        description = image_to_description(path['image_path'])
        document.append(
            Document(
                page_content=description,
                metadata = {
                    "type": "image",
                    "page": path['page'],
                    "image_path": path["image_path"],
                    "user_id": userId
                }
            )
        )
    return document

