import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")
API_BASE_URL = "https://v3.football.api-sports.io"
SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")
DEBUG = os.getenv("FLASK_DEBUG", "True") == "True"

# Temporada actual (ajustada al calendario futbolístico europeo)
from datetime import datetime
_now = datetime.now()
CURRENT_SEASON = _now.year if _now.month >= 7 else _now.year - 1

# Ligas disponibles en la app
LEAGUES = {
    "Premier League": 39,
    "La Liga":        140,
    "Serie A":        135,
    "Bundesliga":     78,
    "Ligue 1":        61,
    "Champions League": 2,
}
