from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()
model = joblib.load("models/iris.joblib")

@app.get("/health")
def health():
    return {"status":"ok"}

class IrisIn(BaseModel):
    features: list[float]
@app.post("/predict")
def predict(body: IrisIn):
    pred = model.predict([body.features])
    return {"prediction": int(pred[0])}