# ⚽ Football Stats Dashboard — CS50x 2026 Final Project

**Autor:** Jose Leonardo Chirinos  
**GitHub:** jlchc514  
**edX:** joseChirinos514  
**Ciudad y país:** Caracas, Venezuela  
**Fecha de grabación:** 13/12/2026

#### Video Demo: https://youtu.be/lX7mdKqWiSQ

#### Description:

Football Stats Dashboard es una aplicación web completa de estadísticas de fútbol desarrollada como proyecto final para el curso Harvard CS50x 2026. Permite a los usuarios explorar tablas de posiciones, próximos partidos, resultados recientes, top goleadores, perfiles de jugadores, estadísticas detalladas por equipo, comparativos entre equipos y búsquedas, todo con datos en tiempo real (o de ejemplo cuando la API externa no esté disponible) y una interfaz moderna de tema oscuro.

El proyecto está construido con Python y Flask como backend, SQLite como base de datos para cache y favoritos, HTML/CSS/JavaScript en el frontend, Chart.js para visualizaciones, y la API de API-Football v3 como fuente de datos externos. Incluye seis ligas europeas: Premier League, La Liga, Serie A, Bundesliga, Ligue 1 y Champions League.

## ¿Qué hace cada archivo?

### Backend (Python + Flask)

**`app.py`**: Contiene todas las rutas de la aplicación web. Define los endpoints principales: `/` (inicio con listado de ligas), `/league/<id>` (detalle de liga con tabla de posiciones, próximos partidos, recientes y goleadores), `/team/<id>` (detalle de equipo con estadísticas y métricas avanzadas), `/player/<id>` (perfil de jugador), `/compare` (comparador de dos equipos), `/search` (búsqueda de equipos y jugadores), `/api/standings/<id>`, `/api/top-scorers/<id>`, `/api/teams/<id>` y `/api/team-advanced-stats/<id>` (endpoints JSON para consumo por JavaScript), y las rutas de favoritos `/favorites/add` y `/favorites/remove/<id>`. También inicializa la base de datos SQLite al arrancar.

**`api.py`**: Wrapper de la API de API-Football v3. Implementa funciones para consultar standings, fixtures (próximos y recientes), equipos, estadísticas de equipo, jugadores, goleadores y estadísticas de partido (`/fixtures/statistics`). Incluye un sistema de caché automático usando SQLite y un fallback a datos mock (`data/mock_data.json`) que permite que la aplicación siga funcionando incluso si la API externa no está disponible, la cuenta está suspendida o no hay conexión a internet.

**`database.py`**: Gestiona la base de datos SQLite. Crea automáticamente las tablas `cache` (para almacenar respuestas de la API con TTL de 6 horas) y `favorites` (para guardar equipos y jugadores favoritos del usuario). Proporciona funciones `cache_get`, `cache_set`, `add_favorite`, `get_favorites` y `remove_favorite`.

**`config.py`**: Archivo de configuración. Carga las variables de entorno desde `.env` (API key, clave secreta de Flask, modo debug). Define las seis ligas disponibles con sus IDs de API-Football y calcula la temporada actual de forma dinámica según el calendario futbolístico europeo (temporada 2025 en diciembre de 2026, por ejemplo).

### Frontend (HTML, CSS, JavaScript)

**`templates/layout.html`**: Plantilla base con navbar (logo, buscador, enlace al comparador), contenedor principal, footer y carga de Chart.js desde CDN.

**`templates/index.html`**: Página principal con grid de ligas y sección de resultados de búsqueda (equipos y jugadores).

**`templates/league.html`**: Detalle de liga con tabla de posiciones color-codificada (Champions en azul, Europa en amarillo, Descenso en rojo), próximos partidos, resultados recientes y top goleadores.

**`templates/team.html`**: Detalle de equipo con tarjetas de estadísticas clásicas (victorias, empates, derrotas, goles a favor/en contra, porterías a cero), gráfico de barras de goles por minuto, y una sección de métricas avanzadas (posesión media, tiros por partido, tiros a puerta, esquinas, faltas y precisión de tiro) con su propio gráfico de barras generado con Chart.js. Incluye botón para agregar a favoritos.

**`templates/player.html`**: Perfil de jugador con foto, nacionalidad, edad, equipo, posición y estadísticas (goles, asistencias, apariciones, minutos, tarjetas amarillas y rojas).

**`templates/compare.html`**: Comparador de dos equipos con selectores desplegables por liga, tabla comparativa lado a lado resaltando al ganador en cada métrica, y gráfico radar de Chart.js comparando visualmente ambos equipos.

**`static/css/style.css`**: Estilos con tema oscuro (fondo `#0a0e1a`, acentos verdes `#22c55e`), tipografía Barlow y Barlow Condensed, diseño responsive con CSS Grid y media queries, tarjetas, tablas, botones y elementos de UI consistentes.

**`static/js/main.js`**: Interactividad del frontend. Maneja el clic en botones de favoritos (envío vía `fetch` al endpoint `/favorites/add`) y permite hacer clic en cualquier fila de la tabla de posiciones para navegar al detalle del equipo.

### Datos

**`data/mock_data.json`**: Archivo con datos de ejemplo para las seis ligas (tabla de posiciones, próximos partidos, recientes, equipos, estadísticas, goleadores y jugadores). Se usa como respaldo cuando la API de API-Football no responde o no hay API key configurada.

---

## Decisiones de diseño

1. **Cache en SQLite con TTL de 6 horas**: El plan gratuito de API-Football permite solo 100 peticiones por día. Al cachear las respuestas, evitamos consumir el cupo en cada recarga y la app carga más rápido.

2. **Fallback a datos mock**: Si la cuenta de API-Football queda suspendida (por uso de VPN, múltiples cuentas gratuitas, etc.) o no hay conexión, la aplicación usa `data/mock_data.json` automáticamente. Esto garantiza que el proyecto sea demostrable en cualquier entorno.

3. **Temporada dinámica**: En lugar de hardcodear un año, `config.py` calcula la temporada actual según la fecha (calendario europeo: si el mes es julio o posterior, usa el año actual; si no, el anterior).

4. **Métricas avanzadas**: Más allá de los datos clásicos de standings, se consumen las estadísticas de partido (`/fixtures/statistics`) para calcular posesión media, tiros por partido, precisión de tiro, esquinas y faltas, presentadas en tarjetas y un gráfico de barras en la página de cada equipo.

5. **Tema oscuro y responsive**: Diseño moderno con CSS Grid y media queries para verse bien en móviles y escritorio.

---

## Instalación rápida

```bash
cd football-dashboard
python -m venv venv
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Editar .env con tu API key de API-Football (opcional)
python app.py
```

Abrir http://127.0.0.1:5000

---

## Stack

Python 3 · Flask · SQLite · HTML5 · CSS3 · JavaScript · Chart.js · API-Football v3

---

## Licencia

Proyecto educativo para Harvard CS50x 2026.
