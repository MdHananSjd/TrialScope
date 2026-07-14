from fastapi import APIRouter, UploadFile, File
from typing import List
from modules.load_vector_store import load_vectorstore
from fastapi.responses import JSONResponse
from logger import logger


router = APIRouter()

@router.post("/upload_pdfs/")
async def upload_files(files:list[UploadFile] = File(...)):
    try:
        logger.info("Recieved uploaded files")
        load_vectorstore(files)
        logger.info("Documents added to vector store!")
        return {
            "message": "Files processed and vector store updated"
        }
    except Exception as e:
        logger.debug("Error during PDF upload")
        JSONResponse(status_code=500, content={"error":str(e)})