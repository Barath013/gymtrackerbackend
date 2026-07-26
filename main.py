from fastapi import FastAPI
from api_and_services.auth_api import router as auth_router
from api_and_services.page_api import router as page_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000","http://localhost:3000/home","https://gymtrackerfrontend.vercel.app/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router)
app.include_router(page_router)