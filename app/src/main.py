from fastapi import FastAPI
import os, asyncio

app = FastAPI()

VERSION = os.getenv("VERSION", "v1")

@app.get("/")
async def root():
    await asyncio.sleep(2)
    return {
        "message": "Hola mundo desde KNative",
        "version": VERSION
    }
    
@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": VERSION
    }

