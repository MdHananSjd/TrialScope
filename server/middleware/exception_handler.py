from fastapi import Request
from fastapi.responses import JSONResponse
from logger import logger

#The parameter `request` is an instance of the `Request` class from the FastAPI framework. It represents the incoming HTTP request and provides access to various attributes and methods related to the request, such as headers, query parameters, body content, and more.
async def catch_exception_middleware(request:Request, call_next):
    try:
        return await call_next(request)
    except Exception as exc:
        logger.exception("Unhandled Exception!")
        return JSONResponse(status_code=500, content={"Error":str(exc)})