from fastapi import APIRouter, Form
from fastapi.responses import JSONResponse
from modules.llm import get_llm_chain
from modules.query_handlers import query_chain
from langchain_core.documents import Document
from langchain.schema import BaseRetriever
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone
from logger import logger
from pydantic import Field
from typing import List, Optional
import os

router = APIRouter()

@router.post("/ask/")
async def ask_question(question: str = Form(...)):
    try:
        logger.info(f"User query: {question}")
        #embed model and pinecone setup
        pc = Pinecone(api_key=os.environ("PINECONE_API_KEY"))
        index = pc.Index("PINECONE_INDEX_NAME")
        embed_model = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        embedded_query = embed_model.embed_query(question)
        res = index.query(vector=embedded_query, top_k=3, include_metadata=True)

        docs = [
            Document(
                page_content = match["metadata"].get("text", ""),
                metadata = match["metadata"]
            ) for match in res["matches"]
        ]

    except Exception as e:
        logger.Exception("Error processing question")
        JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )