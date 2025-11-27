from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

AI_SERVER_URL = "http://localhost:5001/infer"

@app.post("/frames")
async def receive_frame(frame: UploadFile):
    image_bytes = await frame.read()

    # AI 서버로 프레임 전달
    ai_response = requests.post(
        AI_SERVER_URL,
        files={"frame": ("frame.jpg", image_bytes, "image/jpeg")}
    )

    # AI 서버가 이미지(jpg)를 반환 → 그대로 클라이언트로 전송
    return Response(content=ai_response.content, media_type="image/jpeg")
