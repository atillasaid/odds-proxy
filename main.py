import os
import requests
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI()

API_KEY = os.getenv("ODDS_API_KEY")

LEAGUES = {
    "EPL": "soccer_epl",
    "LaLiga": "soccer_spain_la_liga",
    "SerieA": "soccer_italy_serie_a",
    "Bundesliga": "soccer_germany_bundesliga",
    "Ligue1": "soccer_france_ligue_one"
}

BASE_URL = "https://api.the-odds-api.com/v4/sports/{}/odds"


@app.get("/")
def root():
    return {"status": "Odds Proxy Running"}


@app.get("/odds")
def get_odds(league: str):
    if league not in LEAGUES:
        raise HTTPException(status_code=400, detail="Invalid league")

    if not API_KEY:
        raise HTTPException(status_code=500, detail="API key not configured")

    url = BASE_URL.format(LEAGUES[league])

    params = {
        "apiKey": API_KEY,
        "regions": "eu",
        "markets": "h2h",
        "oddsFormat": "decimal"
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        data = response.json()

        if response.status_code != 200:
            return JSONResponse(
                status_code=response.status_code,
                content=data
            )

        return JSONResponse(content=data)

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))
