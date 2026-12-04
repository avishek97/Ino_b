from src.r2client import r2
from src.RAG.helpers import extract_text_chunks, extract_images, create_image_document
import pymupdf
from src.vector_store import vector_store


async def embeddingDocs(userId):

    documents = []
    paginator = r2.get_paginator("list_objects_v2")
    list = r2.list_objects_v2(
        Bucket="multi-pdf"
    )
    processed=0
    total = len(list["Contents"])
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

            text_document = extract_text_chunks(pdf)
            image_data = extract_images(pdf, userId)
            image_description = create_image_document(image_data)

            document = text_document + image_description
            documents.extend(document)
    vector_store(document)