from fastapi import APIRouter, UploadFile, File
from typing import List, Optional
from modules.load_vector_store import load_vectorstore
from fastapi.responses import JSONResponse
from logger import logger

router = APIRouter()

@router.post("/upload_pdfs/")
async def upload_files(files: Optional[list[UploadFile]] = None):
    try:

        if not files:
            logger.info("Recieved upload files: None")
            return{
                "message" : "Endpoint reached successfully but no documents attached"
            }

        logger.info("Recieved uploaded files")
        load_vectorstore(files)
        logger.info("Documents added to vector store!")
        return {
            "message": "Files processed and vector store updated"
        }
    except Exception as e:
        logger.debug("Error during PDF upload")
        JSONResponse(status_code=500, content={"error":str(e)})