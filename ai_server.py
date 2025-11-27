from fastapi import FastAPI, UploadFile
from fastapi.responses import Response
from PIL import Image, ImageDraw
import io
import random

app = FastAPI()

@app.post("/infer")
async def infer(frame: UploadFile):
    img_bytes = await frame.read()

    img = Image.open(io.BytesIO(img_bytes))
    draw = ImageDraw.Draw(img)

    # 랜덤 박스 오버레이 (예시)
    w, h = img.size
    x1 = random.randint(0, w//2)
    y1 = random.randint(0, h//2)
    x2 = x1 + random.randint(50, 150)
    y2 = y1 + random.randint(50, 150)

    draw.rectangle([x1, y1, x2, y2], outline="red", width=4)
    draw.text((x1, y1 - 10), "Helmet Check", fill="red")

    # 이미지 반환
    output_buffer = io.BytesIO()
    img.save(output_buffer, format="JPEG")
    processed_img_bytes = output_buffer.getvalue()

    return Response(content=processed_img_bytes, media_type="image/jpeg")
