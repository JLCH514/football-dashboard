# 🚀 Despliegue — Football Stats Dashboard

## Requisitos previos

- Python 3.9+
- Cuenta gratuita en [API-Football](https://www.api-football.com) (100 peticiones/día en el plan gratuito)
- Una API key válida

## 1. Clonar y preparar el entorno

```bash
cd football-dashboard

# Crear entorno virtual
python -m venv venv

# Activarlo
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## 2. Variables de entorno

Copia el archivo de ejemplo y rellena tus valores:

```bash
cp .env.example .env
```

Contenido del `.env`:

```env
API_FOOTBALL_KEY=tu_api_key_de_api_football
FLASK_SECRET_KEY=una_cadena_aleatoria_larga_y_segura
FLASK_DEBUG=True
```

> ⚠️ Nunca subas tu `.env` con claves reales a un repositorio público.

## 3. Ejecutar en desarrollo

```bash
python app.py
```

Luego abre: http://127.0.0.1:5000

La base de datos SQLite (`data/cache.db`) y la carpeta `data/` se crean automáticamente la primera vez.

## 4. Ejecutar en producción (opcional)

Si vas a desplegar en un servidor (Render, Railway, Fly.io, PythonAnywhere, etc.):

```bash
# Usar un servidor WSGI como gunicorn
pip install gunicorn

gunicorn app:app --bind 0.0.0.0:$PORT
```

Asegúrate de que `FLASK_DEBUG=False` y `FLASK_SECRET_KEY` sea una cadena aleatoria segura en producción.

## Estructura de carpetas

```
football-dashboard/
├── app.py              # Rutas Flask y lógica de vistas
├── api.py              # Wrapper de API-Football con cache en SQLite
├── database.py         # SQLite: cache + favoritos (se crea solo)
├── config.py           # Configuración, ligas y temporada actual
├── requirements.txt    # Dependencias Python
├── .env                # Variables de entorno (no subir a git)
├── .env.example        # Ejemplo de variables de entorno
├── DEPLOY.md           # Esta guía
├── API.md              # Documentación de endpoints
├── static/
│   ├── css/style.css   # Estilos
│   └── js/main.js      # Interactividad (favoritos, tabla)
└── templates/
    ├── layout.html     # Base con navbar y Chart.js
    ├── index.html      # Inicio y buscador
    ├── league.html     # Tabla de posiciones y fixtures
    ├── team.html       # Detalle de equipo + gráfico de goles
    ├── player.html     # Perfil de jugador
    └── compare.html    # Comparador de equipos con gráfico radar
```

## Solución de problemas comunes

| Problema | Solución |
|----------|----------|
| `sqlite3.OperationalError: unable to open database file` | La carpeta `data/` ahora se crea automáticamente. Si usas una versión antigua, ejecuta `mkdir data` manualmente. |
| API devuelve error 401/403 | Verifica que `API_FOOTBALL_KEY` esté correcta en `.env` y que no hayas agotado las 100 peticiones diarias del plan gratuito. |
| Página en blanco o error 500 | Revisa la consola de Flask. El código ahora captura errores de API y devuelve listas vacías en lugar de romper la app. |
| Temporada desactualizada | `config.py` calcula la temporada automáticamente según la fecha actual (calendario europeo). |
