# 📡 Documentación de API — Football Stats Dashboard

## Endpoints internos (Flask)

| Método | Ruta | Descripción | Parámetros |
|--------|------|-------------|------------|
| `GET` | `/` | Página principal con lista de ligas | — |
| `GET` | `/league/:league_id` | Detalle de una liga: posiciones, próximos partidos, recientes, goleadores | `league_id` (int) |
| `GET` | `/team/:team_id` | Detalle de un equipo con estadísticas y gráfico de goles | `team_id`, `league` (query) |
| `GET` | `/player/:player_id` | Perfil de jugador con sus estadísticas | `player_id` |
| `GET` | `/compare` | Comparador de dos equipos con gráfico radar | `league`, `team_a`, `team_b` (query) |
| `GET` | `/search?q=...` | Búsqueda de equipos y jugadores | `q` (query) |
| `POST` | `/favorites/add` | Agregar equipo o jugador a favoritos (JSON) | `type`, `id`, `name`, `logo` (body) |
| `POST` | `/favorites/remove/:fav_id` | Eliminar un favorito | `fav_id` (path) |
| `GET` | `/api/standings/:league_id` | JSON: tabla de posiciones de una liga | `league_id` (path) |
| `GET` | `/api/top-scorers/:league_id` | JSON: top goleadores de una liga | `league_id` (path) |
| `GET` | `/api/teams/:league_id` | JSON: lista de equipos de una liga (para selects) | `league_id` (path) |

## Ligas soportadas (config.py)

| Nombre | ID API-Football |
|--------|-----------------|
| Premier League | 39 |
| La Liga | 140 |
| Serie A | 135 |
| Bundesliga | 78 |
| Ligue 1 | 61 |
| Champions League | 2 |

## API externa: API-Football v3

Base URL: `https://v3.football.api-sports.io`

Encabezado requerido: `x-apisports-key: TU_API_KEY`

Endpoints usados internamente por `api.py`:
- `standings` — tabla de posiciones
- `fixtures` — partidos (próximos y recientes)
- `teams` — información y búsqueda de equipos
- `teams/statistics` — estadísticas detalladas por equipo
- `players/topscorers` — goleadores
- `players/topassists` — asistidores
- `players` — información y búsqueda de jugadores

## Cache

- Las respuestas de la API externa se guardan en SQLite (`data/cache.db`, tabla `cache`).
- TTL (tiempo de vida): 6 horas.
- Después de 6 horas, la siguiente consulta vuelve a llamar a la API y actualiza el cache.

## Favoritos

- Tabla `favorites` en SQLite.
- Campos: `id`, `type` (`team` o `player`), `item_id`, `name`, `logo`.
- No requiere autenticación de usuario (favoritos globales por dispositivo/base de datos).
