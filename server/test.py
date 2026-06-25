from fastapi import FastAPI

app = FastAPI()

@app.get("/") #defines a get endpoint at the root url. the sanity check function is called.
async def sanity_check(): 
    return {
        "message": "Server online"
    }

