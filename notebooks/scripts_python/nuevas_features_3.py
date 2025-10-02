import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
import mysql.connector
import numpy as np

# Cargar variables del .env
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT", 3306)  # valor por defecto si no está en .env

# Conexión a MySQL
engine = create_engine(f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# Conexión con mysql.connector para UPDATE
conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME,
    port=DB_PORT
)
cursor = conn.cursor()

# Eliminar filas de temporadas 2023/2024 y 2024/2025
cursor.execute("""
    DELETE FROM clean_matches_features
    WHERE season IN ('2023/2024', '2024/2025')
""")
conn.commit()

# Cargar tabla de partidos
df = pd.read_sql("SELECT * FROM clean_matches_features", engine)

# Crear columna indicadora falta_prev_pos
df['falta_prev_pos'] = (df['round'] == 1).astype(int)

# En round = 1, sustituir diff_prev_position NULL por 0
mask_round1 = (df['round'] == 1) & (df['diff_prev_position'].isna())
df.loc[mask_round1, 'diff_prev_position'] = 0

# Crear columna indicadora falta_last_pos (season 2010/2011)
df['falta_last_pos'] = (df['season'] == "2010/2011").astype(int)

# Actualizar tabla
update_cols = ['falta_prev_pos', 'falta_last_pos', 'diff_prev_position']

for idx, row in df.iterrows():
    set_clause = ", ".join([f"{col}=%s" for col in update_cols])
    values = tuple(None if pd.isna(row[col]) else row[col] for col in update_cols) + (row['match_id'],)
    sql = f"UPDATE clean_matches_features SET {set_clause} WHERE match_id=%s"
    cursor.execute(sql, values)

conn.commit()
cursor.close()
conn.close()

print("Actualización completada.")