from src.r2client import r2
from src.RAG.helpers import extract_text_chunks, extract_images, create_image_document
import pymupdf
from src.vector_store import vector_store
from src.websocket_manager import manager


async def embeddingDocs(userId):

    documents = []
    paginator = r2.get_paginator("list_objects_v2")
    list = r2.list_objects_v2(
        Bucket="multi-pdf"
    )
    await manager.send(userId, {"status""IN_PROGRESS""message": "Collecting Documents", "Progress": 20})
    processed=0
    for pdf_list in paginator.paginate(Bucket="multi-pdf", Prefix=f"{userId}/"):
        for one_pdf in pdf_list.get("Contents", []):
            processed+=1
            key = one_pdf["Key"]
            response = r2.get_object(Bucket="multi-pdf", Key=key)
            # REMEMBER: streaming body not the actual pdf
            pdf_bytes = response["Body"].read()    

            # pdf open directly from memory
            pdf = pymupdf.open(
                stream=pdf_bytes,
                filetype="pdf"
            )
            await manager.send(userId, {"status":"IN_PROGRESS","message": "Parsing the Documents", "Progress": 30})

            text_document = await extract_text_chunks(pdf, userId)
            image_data = await extract_images(pdf, userId)
            image_description = await create_image_document(image_data, userId)
            await manager.send(userId, {"status":"IN_PROGRESS","message": "Parsing Completed", "Progress": 60})
            document = text_document + image_description
            documents.extend(document)
            await manager.send(userId, {"status":"IN_PROGRESS","message": "Documentizing...", "Progress": 80})
    vector_store(documents)
    await manager.send(userId, {"status":"COMPLETED","message": "Documentizing...", "Progress": 100})