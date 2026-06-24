from fastapi import FastAPI
import json

app = FastAPI()

with open("market_report.json", "r", encoding="utf-8") as f:
    report = json.load(f)


@app.get("/")
def home():
    return {"message": "Market Intelligence API"}


@app.get("/report")
def get_report():
    return report


@app.get("/themes")
def get_themes():
    return report["themes"]


@app.get("/startup_ideas")
def get_startup_ideas():

    ideas = []

    for theme in report["themes"]:
        ideas.extend(theme["startup_ideas"])

    return ideas