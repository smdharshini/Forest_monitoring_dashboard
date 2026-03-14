from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/forest-data")
def get_forest_data():

    forest_loss = random.randint(50, 300)
    degradation_rate = round(random.uniform(0.05, 0.3), 2)

    if degradation_rate < 0.1:
        condition = "Healthy"
        status = "Normal"
    elif degradation_rate < 0.2:
        condition = "Moderate Degradation"
        status = "Warning"
    else:
        condition = "High Deforestation Risk"
        status = "Critical"

    return {
        "region": "Western Ghats",
        "forest_condition": condition,
        "forest_loss_km2": forest_loss,
        "degradation_rate": f"{degradation_rate}% per year",
        "status": status
    }