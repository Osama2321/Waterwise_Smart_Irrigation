from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
from .ai_engine import WaterWiseAI

app = FastAPI()
ai = WaterWiseAI()

@app.post("/analyze")
async def analyze(
    crop: str = Form(...),
    moisture: int = Form(...),
    temp: int = Form(...),
    image: UploadFile = File(...)
):
    img_data = await image.read()
    report, _ = ai.generate_advice(img_data, moisture, crop, temp)
    return {"report": report}

@app.get("/audio")
async def get_audio():
    return FileResponse("assets/advice.mp3", media_type="audio/mpeg")