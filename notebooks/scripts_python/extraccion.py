import os
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

# Cargar variables del .env (está en la misma carpeta que el script)
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)

# Leer variables de conexión
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# Ruta de los CSV
MATCHES_CSV = "../csv/Matches.csv"
STANDINGS_CSV = "../csv/Standings.csv"

# Leer los CSV
matches = pd.read_csv(MATCHES_CSV, encoding='utf-8')
standings = pd.read_csv(STANDINGS_CSV, encoding='utf-8')

# --- Normalizar columnas de matches ---
matches.columns = matches.columns.str.strip().str.lower()       # quitar espacios y pasar a minúsculas
matches.rename(columns={"seasson": "season"}, inplace=True)    # corregir typo

# --- Normalizar columnas de standings ---
standings.columns = standings.columns.str.strip().str.lower().str.replace(' ', '_')  # quitar espacios, pasar a minúsculas y cambiar ' ' por '_'
standings.rename(columns={"rank": "final_position"}, inplace=True)  # renombrar columna rank

# Conectar a MySQL
conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()

# --- Limpiar tablas antes de insertar ---
cursor.execute("DELETE FROM raw_matches")
cursor.execute("DELETE FROM raw_standings")

# --- Insertar datos en raw_matches ---
match_cols = ["competition", "date", "local_team", "local_coach", "local_formation",
              "local_goals", "local_team_id", "away_team", "away_formation",
              "away_goals", "away_team_id", "away_coach", "season", "round"]

for _, row in matches.iterrows():
    values = tuple(None if pd.isna(row[col]) else row[col] for col in match_cols)
    sql = f"INSERT INTO raw_matches ({', '.join(match_cols)}) VALUES ({', '.join(['%s']*len(match_cols))})"
    cursor.execute(sql, values)

# --- Insertar datos en raw_standings ---
week_cols = [f"week_{i}" for i in range(1, 39)]  # genera week_1, week_2, ..., week_38
stand_cols = ["final_position", "team"] + week_cols + ["season"]

for _, row in standings.iterrows():
    values = tuple(None if pd.isna(row[col]) else row[col] for col in stand_cols)
    sql = f"INSERT INTO raw_standings ({', '.join([f'`{col}`' for col in stand_cols])}) VALUES ({', '.join(['%s']*len(stand_cols))})"
    cursor.execute(sql, values)

# Confirmar cambios y cerrar conexión
conn.commit()
cursor.close()
conn.close()

print("Importación completada")