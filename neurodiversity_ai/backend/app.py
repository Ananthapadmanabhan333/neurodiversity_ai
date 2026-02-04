from fastapi import FastAPI, File, UploadFile
from video_processing import process_video
from behaviour_analysis import analyze_behaviour
from risk_model import predict_risk
from llm_support import generate_support_plan

app = FastAPI(title="Early Neurodiversity Screening System")

@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    video_path = f"data/temp_videos/{file.filename}"

    with open(video_path, "wb") as f:
        f.write(await file.read())

    features = process_video(video_path)
    behaviour = analyze_behaviour(features)
    risk = predict_risk(behaviour)
    support = generate_support_plan(risk, behaviour)

    return {
        "risk_assessment": risk,
        "behaviour_summary": behaviour,
        "support_plan": support
    }