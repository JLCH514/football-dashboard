from flask import Flask, render_template, request, jsonify, redirect, url_for
from config import SECRET_KEY, DEBUG, LEAGUES
import api
import database

app = Flask(__name__)
app.secret_key = SECRET_KEY

database.init_db()

# ── Página principal ──────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", leagues=LEAGUES)

# ── Liga ─────────────────────────────────────────────────────────────────────

@app.route("/league/<int:league_id>")
def league(league_id):
    league_name = next((k for k, v in LEAGUES.items() if v == league_id), "Liga")
    standings    = api.get_standings(league_id)
    
    next_matches = api.get_fixtures(league_id, next_n=5)
    last_matches = api.get_recent_fixtures(league_id, last_n=5)
    top_scorers  = api.get_top_scorers(league_id)[:5]
    return render_template("league.html",
        league_name=league_name,
        league_id=league_id,
        standings=standings,
        next_matches=next_matches,
        last_matches=last_matches,
        top_scorers=top_scorers
    )

# ── Equipo ────────────────────────────────────────────────────────────────────

@app.route("/team/<int:team_id>")
def team(team_id):
    league_id  = request.args.get("league", 39, type=int)
    team_data  = api.get_team(team_id)
    team_stats = api.get_team_stats(team_id, league_id)
    advanced_stats = api.get_team_match_stats_aggregate(team_id, league_id)
    return render_template("team.html",
        team=team_data,
        stats=team_stats,
        advanced_stats=advanced_stats,
        league_id=league_id,
        leagues=LEAGUES
    )


@app.route("/api/team-advanced-stats/<int:team_id>")
def api_team_advanced_stats(team_id):
    """Endpoint JSON con métricas avanzadas agregadas de un equipo."""
    league_id = request.args.get("league", 39, type=int)
    stats = api.get_team_match_stats_aggregate(team_id, league_id)
    return jsonify(stats)

# ── Jugador ───────────────────────────────────────────────────────────────────

@app.route("/player/<int:player_id>")
def player(player_id):
    player_data = api.get_player(player_id)
    return render_template("player.html", player=player_data)

# ── Comparador ────────────────────────────────────────────────────────────────

@app.route("/compare")
def compare():
    league_id = request.args.get("league", 39, type=int)
    team_a_id = request.args.get("team_a", type=int)
    team_b_id = request.args.get("team_b", type=int)

    team_a = team_b = stats_a = stats_b = None
    if team_a_id:
        team_a  = api.get_team(team_a_id)
        stats_a = api.get_team_stats(team_a_id, league_id)
    if team_b_id:
        team_b  = api.get_team(team_b_id)
        stats_b = api.get_team_stats(team_b_id, league_id)

    # Lista de equipos de la liga para los selects del comparador
    standings = api.get_standings(league_id)
    teams_compare = [
        {
            "id": t["team"]["id"],
            "name": t["team"]["name"],
            "logo": t["team"]["logo"],
        }
        for t in standings
    ] if standings else []

    return render_template("compare.html",
        team_a=team_a, stats_a=stats_a,
        team_b=team_b, stats_b=stats_b,
        leagues=LEAGUES, league_id=league_id,
        teams_compare=teams_compare
    )

# ── Búsqueda ──────────────────────────────────────────────────────────────────

@app.route("/search")
def search():
    query = request.args.get("q", "")
    teams   = api.search_teams(query)   if query else []
    players = api.search_players(query) if query else []
    return render_template("index.html",
        leagues=LEAGUES,
        search_query=query,
        search_teams=teams,
        search_players=players
    )

# ── API JSON (para fetch desde JS) ───────────────────────────────────────────

@app.route("/api/standings/<int:league_id>")
def api_standings(league_id):
    return jsonify(api.get_standings(league_id))

@app.route("/api/top-scorers/<int:league_id>")
def api_top_scorers(league_id):
    return jsonify(api.get_top_scorers(league_id))

@app.route("/api/teams/<int:league_id>")
def api_teams(league_id):
    """Devuelve los equipos de una liga (para selects del comparador)."""
    standings = api.get_standings(league_id)
    teams = [
        {
            "id": t["team"]["id"],
            "name": t["team"]["name"],
            "logo": t["team"]["logo"],
        }
        for t in standings
    ] if standings else []
    return jsonify(teams)

# ── Favoritos ─────────────────────────────────────────────────────────────────

@app.route("/favorites/add", methods=["POST"])
def add_favorite():
    data = request.get_json()
    database.add_favorite(data["type"], data["id"], data["name"], data.get("logo"))
    return jsonify({"ok": True})

@app.route("/favorites/remove/<int:fav_id>", methods=["POST"])
def remove_favorite(fav_id):
    database.remove_favorite(fav_id)
    return jsonify({"ok": True})

# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=DEBUG)

