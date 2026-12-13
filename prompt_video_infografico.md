# 🎬 Prompt para generar un video infográfico del proyecto

Copia y pega este prompt en una IA generativa de video (Gemini, NotebookLM, Runway, Pika, Luma, etc.) o úsalo como guía para crear el video demo requerido por CS50x.

---

## Prompt (en inglés, recomendado para mejores resultados)

> Create a 3-5 minute infographic-style demo video for a CS50x 2026 final project called **"Football Stats Dashboard"**.
>
> The project is a Flask web application that displays football (soccer) statistics using the API-Football v3 API, with SQLite caching and Chart.js visualizations.
>
> **Video structure:**
> 1. **Intro (0:00-0:30):** Title card, project name, stack (Python, Flask, SQLite, HTML/CSS/JS, Chart.js, API-Football), and a one-sentence pitch.
> 2. **Home page (0:30-1:00):** Show the landing page with the 6 European leagues (Premier League, La Liga, Serie A, Bundesliga, Ligue 1, Champions League). Mention the dark theme and responsive design.
> 3. **League page (1:00-1:45):** Navigate to a league (e.g., Premier League). Show the standings table with color coding (Champions/Europa/Relegation), upcoming fixtures, recent results, and top scorers.
> 4. **Team page (1:45-2:30):** Click a team. Show team details, stats cards (wins, draws, goals, clean sheets), and the bar chart of goals by minute. Show the "Add to favorites" star button.
> 5. **Player page (2:30-3:00):** Click a player. Show photo, nationality, age, position, and stats (goals, assists, appearances, cards).
> 6. **Compare page (3:00-3:45):** Use the dropdown selectors to pick two teams. Show the side-by-side comparison table and the radar chart.
> 7. **Search & Favorites (3:45-4:15):** Search for a team or player. Show the favorites being saved via the JSON API endpoint.
> 8. **Outro (4:15-5:00):** Summary of key features (cache in SQLite to save API calls, error handling, dynamic season calculation), stack recap, and "CS50x Final Project 2026" closing card.
>
> **Visual style:**
> - Dark theme (#0a0e1a background, green #22c55e accents)
> - Clean, modern typography (Barlow / Barlow Condensed)
> - Smooth screen recording or motion-graphic style
> - On-screen text labels for each feature
> - Subtle animations for charts appearing
>
> **Tone:** Energetic, academic but accessible, suitable for a CS50 final project submission.
>
> **Output:** MP4, 1080p, 16:9, with background music (lo-fi or upbeat instrumental) and optional Spanish/English voiceover.

---

## Prompt (en español, si tu herramienta lo soporta en español)

> Crea un video infográfico de 3-5 minutos para el proyecto final de CS50x 2026 llamado **"Football Stats Dashboard"**.
>
> Es una aplicación web en Flask que muestra estadísticas de fútbol usando la API de API-Football v3, con cache en SQLite y visualizaciones con Chart.js.
>
> **Estructura del video:**
> 1. **Intro (0:00-0:30):** Tarjeta de título, nombre del proyecto, stack tecnológico (Python, Flask, SQLite, HTML/CSS/JS, Chart.js, API-Football) y una frase de presentación.
> 2. **Página de inicio (0:30-1:00):** Mostrar la landing con las 6 ligas europeas. Mencionar el tema oscuro y diseño responsivo.
> 3. **Página de liga (1:00-1:45):** Entrar a una liga (ej. Premier League). Mostrar tabla de posiciones con colores (Champions/Europa/Descenso), próximos partidos, resultados recientes y top goleadores.
> 4. **Página de equipo (1:45-2:30):** Hacer clic en un equipo. Mostrar detalles, tarjetas de estadísticas (victorias, empates, goles, porterías a cero) y el gráfico de barras de goles por minuto. Mostrar el botón estrella de favoritos.
> 5. **Página de jugador (2:30-3:00):** Hacer clic en un jugador. Mostrar foto, nacionalidad, edad, posición y estadísticas (goles, asistencias, partidos, tarjetas).
> 6. **Página de comparación (3:00-3:45):** Usar los desplegables para elegir dos equipos. Mostrar tabla comparativa lado a lado y el gráfico radar.
> 7. **Búsqueda y favoritos (3:45-4:15):** Buscar un equipo o jugador. Mostrar cómo se guardan los favoritos mediante el endpoint JSON.
> 8. **Cierre (4:15-5:00):** Resumen de características clave (cache en SQLite para ahorrar llamadas a la API, manejo de errores, temporada dinámica), resumen del stack y tarjeta de cierre "Proyecto final CS50x 2026".
>
> **Estilo visual:**
> - Tema oscuro (fondo #0a0e1a, acentos verdes #22c55e)
> - Tipografía limpia y moderna (Barlow / Barlow Condensed)
> - Estilo de grabación de pantalla o gráficos en movimiento
> - Etiquetas de texto en pantalla para cada funcionalidad
> - Animaciones sutiles al aparecer los gráficos
>
> **Tono:** Enérgico, académico pero accesible, apto para entrega de proyecto final de CS50.
>
> **Salida:** MP4, 1080p, 16:9, con música de fondo (lo-fi o instrumental alegre) y voz en off opcional en español o inglés.

---

## Consejos para grabar el video tú mismo (opcional)

Si prefieres grabarlo manualmente con OBS, Loom o QuickTime:

1. Abre la app localmente (`python app.py`).
2. Navega por todas las páginas mientras hablas al micrófono.
3. Usa una API key válida para que los datos carguen en tiempo real.
4. Activa los subtítulos o añade texto en pantalla con los nombres de las tecnologías.
5. Exporta en 1080p y súbelo a YouTube (no listado) o Vimeo para el formulario de entrega de CS50.
