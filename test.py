# test.py
import sys
sys.path.insert(0, '.')

import database
database.init_db()  # ← agrega esta línea

from config import API_KEY, CURRENT_SEASON
import api

print("API KEY:", API_KEY[:8], "...")
print("SEASON:", CURRENT_SEASON)

standings = api.get_standings(135)
print("TIPO:", type(standings))
print("LONGITUD:", len(standings) if standings else "VACÍO")
print("PRIMER ITEM:", standings[0] if standings else "NADA")