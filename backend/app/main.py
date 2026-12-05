from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import products

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://inventory-api-frontend-zeta.vercel.app"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
