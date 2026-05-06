from fastapi import FastAPI, UploadFile, File
import shutil
import os
from lab5_metrics.services.metrics_service import analizar
app = FastAPI(
    title="Lab5 Metrics API",
    description="API para análisis estadístico de imágenes",
    version="1.0.0"
)
os.makedirs("data", exist_ok=True)
@app.get("/")
def root():
    return {
        "mensaje": "API de métricas de imágenes funcionando correctamente"
    }
@app.post("/analyze-metrics")
def analyze(file: UploadFile = File(...)):
    path = f"data/{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    resultado = analizar(path)
    return {
        "mensaje": "Análisis completado",
        "resultado": resultado
    }