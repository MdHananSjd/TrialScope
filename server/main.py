from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middleware.exception_handler import catch_exception_middleware

app = FastAPI(title="TrialScope", description="AI Regulatory and Compliance Co-Pilot for Indian Clinical Trials")

@app.get("/")
async def live():
    return {
        "message":"FastAPI server online"
    }

#CORS setup
#allow_origins: which origins are allowed to make cross-origin requests to the server
#allow_methods: which HTTP methods are allowed for cross-origin requests
#allow_credentials: specifies whether credentials (such as cookies or authorization headers) are allowed in cross-origin requests
#allow_headers: which headers are allowed in cross-origin requests
app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"],
    allow_methods=["*"],
    allow_credentials=["*"],
    allow_headers=["*"]
)

#middleware exception handlers
app.middleware("http")(catch_exception_middleware) #this line adds the exception handler function to the fastapi app middleware and is called for every http req

#routers

#1. upload pdf docs

#2. asking query