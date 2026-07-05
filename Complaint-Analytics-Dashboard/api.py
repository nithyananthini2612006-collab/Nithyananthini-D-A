from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# Load CSV Data
df = pd.read_csv("data.csv")


@app.get("/")
def home():
    return {
        "message": "Complaint Analytics Dashboard API is Running"
    }


@app.get("/complaints")
def get_complaints():

    clean_df = df.fillna("")

    return clean_df.to_dict(orient="records")


@app.get("/summary")
def get_summary():

    return {
        "total": len(df),
        "closed": len(df[df["status"] == "Closed"]),
        "open": len(df[df["status"] == "Open"]),
        "pending": len(df[df["status"] == "Pending"])
    }