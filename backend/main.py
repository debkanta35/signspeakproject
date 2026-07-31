from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:3000",   # your frontend's URL
    "http://localhost:5173",   # if using Vite, this is its default port
]
@app.get("/api/test")
def read_root():
    return {"message": "i love you isita"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)