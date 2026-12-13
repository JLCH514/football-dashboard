import os
import json
import requests
from config import API_KEY, API_BASE_URL, CURRENT_SEASON
from database import cache_get, cache_set

HEADERS = {
    "x-apisports-key": API_KEY
}

# ── Cargar datos mock (fallback cuando la API no esté disponible) ──
MOCK_DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "mock_data.json")
try:
    with open(MOCK_DATA_PATH, "r", encoding="utf-8") as f:
        MOCK_DATA = json.load(f)
except Exception:
    MOCK_DATA = {}


def _get_from_mock(endpoint: str, params: dict):
    """Devuelve datos simulados para un endpoint cuando la API real falla."""
    ep = endpoint.replace("/", "_")

    # ── standings ──
    if ep == "standings":
        league_id = params.get("league", 39)
        key = f"standings_{league_id}_2025"
        data = MOCK_DATA.get(key, [])
        # Estructura esperada por get_standings: [{ "league": { "standings": [ [equipos] ] } }]
        return [{"league": {"id": league_id, "standings": [data]}}] if data else []

    # ── fixtures ──
    if ep == "fixtures":
        league_id = params.get("league", 39)
        if "next" in params:
            key = f"fixtures_next_{league_id}_2025"
        else:
            key = f"fixtures_last_{league_id}_2025"
        return MOCK_DATA.get(key, [])

    # ── teams ──
    if ep == "teams":
        team_id = params.get("id")
        if team_id:
            key = f"team_{team_id}"
            team = MOCK_DATA.get(key)
            if team:
                return [{"team": team}]
        return []

    # ── teams/statistics ──
    if ep == "teams_statistics":
        team_id = params.get("team")
        league_id = params.get("league")
        key = f"team_stats_{team_id}_{league_id}_2025"
        return MOCK_DATA.get(key, {})

    # ── players/topscorers ──
    if ep == "players_topscorers":
        league_id = params.get("league", 39)
        key = f"topscorers_{league_id}_2025"
        return MOCK_DATA.get(key, [])

    # ── players ──
    if ep == "players":
        player_id = params.get("id")
        if player_id:
            key = f"player_{player_id}_2025"
            player = MOCK_DATA.get(key)
            if player:
                return [player]
        return []

    # ── fixtures/statistics ──
    if ep == "fixtures_statistics":
        fixture_id = params.get("fixture")
        key = f"fixture_statistics_{fixture_id}"
        return MOCK_DATA.get(key, [])

    return []


def _get(endpoint: str, params: dict):
    """Hace un GET a la API con cache automático y fallback a datos mock."""
    cache_key = endpoint + str(sorted(params.items()))
    cached = cache_get(cache_key)
    if cached:
        return cached

    url = f"{API_BASE_URL}/{endpoint}"
    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        data = response.json().get("response", [])
    except Exception:
        # Si falla la API (clave inválida, cuenta suspendida, sin internet, VPN, etc.),
        # usamos los datos mock como respaldo para que la app siga funcionando.
        data = _get_from_mock(endpoint, params)

    cache_set(cache_key, data)
    return data


# ── Standings ──────────────────────────────────────────────────────────────────

def get_standings(league_id: int, season: int = CURRENT_SEASON):
    data = _get("standings", {"league": league_id, "season": season})
    if data:
        return data[0]["league"]["standings"][0]
    return []


# ── Fixtures ──────────────────────────────────────────────────────────────────

def get_fixtures(league_id: int, season: int = CURRENT_SEASON, next_n: int = 10):
    return _get("fixtures", {
        "league": league_id,
        "season": season,
        "next": next_n
    })

def get_recent_fixtures(league_id: int, season: int = CURRENT_SEASON, last_n: int = 10):
    return _get("fixtures", {
        "league": league_id,
        "season": season,
        "last": last_n
    })


# ── Teams ─────────────────────────────────────────────────────────────────────

def get_team(team_id: int, season: int = CURRENT_SEASON):
    data = _get("teams", {"id": team_id})
    return data[0] if data else None

def get_team_stats(team_id: int, league_id: int, season: int = CURRENT_SEASON):
    data = _get("teams/statistics", {
        "team": team_id,
        "league": league_id,
        "season": season
    })
    return data if data else {}

def search_teams(query: str):
    return _get("teams", {"search": query})


# ── Fixture Statistics (métricas avanzadas por partido) ──────────────────────

def _parse_stat_value(value):
    """Convierte un valor de estadística de la API a float."""
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        cleaned = value.replace("%", "").replace(",", ".").strip()
        try:
            return float(cleaned)
        except ValueError:
            return None
    return None


def get_fixture_statistics(fixture_id: int):
    """Estadísticas de un partido concreto (posesión, tiros, corners, faltas, etc.)."""
    data = _get("fixtures/statistics", {"fixture": fixture_id})
    return data if data else []


def get_team_match_stats_aggregate(team_id: int, league_id: int, last_n: int = 5):
    """Agrega y promedia estadísticas de los últimos N partidos de un equipo en una liga."""
    fixtures = get_recent_fixtures(league_id, last_n=last_n * 4)

    team_fixtures = []
    for f in fixtures:
        teams = f.get("teams", {})
        home_id = teams.get("home", {}).get("id")
        away_id = teams.get("away", {}).get("id")
        if home_id == team_id or away_id == team_id:
            team_fixtures.append(f)
        if len(team_fixtures) >= last_n:
            break

    if not team_fixtures:
        return {}

    accum = {}
    count = 0

    for f in team_fixtures:
        fixture_id = f["fixture"]["id"]
        stats_data = get_fixture_statistics(fixture_id)

        team_stats = None
        for entry in stats_data:
            t = entry.get("team", {})
            if t.get("id") == team_id:
                team_stats = entry.get("statistics", [])
                break

        if not team_stats:
            continue

        count += 1
        for stat in team_stats:
            stat_type = stat.get("type", "")
            num_val = _parse_stat_value(stat.get("value"))
            if num_val is not None:
                accum[stat_type] = accum.get(stat_type, 0) + num_val

    if count == 0:
        return {}

    result = {k: round(v / count, 2) for k, v in accum.items()}
    result["matches_analyzed"] = count
    return result


# ── Players ───────────────────────────────────────────────────────────────────

def get_top_scorers(league_id: int, season: int = CURRENT_SEASON):
    return _get("players/topscorers", {"league": league_id, "season": season})

def get_top_assists(league_id: int, season: int = CURRENT_SEASON):
    return _get("players/topassists", {"league": league_id, "season": season})

def get_player(player_id: int, season: int = CURRENT_SEASON):
    data = _get("players", {"id": player_id, "season": season})
    return data[0] if data else None

def search_players(query: str, season: int = CURRENT_SEASON):
    return _get("players", {"search": query, "season": season})
