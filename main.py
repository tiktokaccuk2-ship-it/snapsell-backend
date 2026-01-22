from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, UploadFile, File
from bg_remove import remove_bg

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later we’ll restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/remove-bg")
async def remove_background(file: UploadFile = File(...)):
    remove_bg(await file.read())
    return {"message": "Background removed"}
