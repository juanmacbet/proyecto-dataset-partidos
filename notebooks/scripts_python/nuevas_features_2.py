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

# Cargar tabla de partidos
df = pd.read_sql("SELECT * FROM clean_matches_features ORDER BY match_date, match_id", engine)

# Inicializar columnas H2H
df['h2h_wins_local'] = 0
df['h2h_wins_away'] = 0
df['h2h_draws'] = 0

# Calcular H2H acumulado
for (local, away), group in df.groupby(['local_team_id', 'away_team_id']):
    # Ordenar por fecha y jornada
    group = group.sort_values(by=['match_date', 'round'])
    # Asegurarse de que solo valores válidos
    group_result = group['result'].where(group['result'].isin(['1','X','2']), np.nan)
    
    wins_local = (group_result == '1').cumsum().shift(fill_value=0)
    wins_away = (group_result == '2').cumsum().shift(fill_value=0)
    draws = (group_result == 'X').cumsum().shift(fill_value=0)
    
    df.loc[group.index, 'h2h_wins_local'] = wins_local
    df.loc[group.index, 'h2h_wins_away'] = wins_away
    df.loc[group.index, 'h2h_draws'] = draws

# Actualizar tabla en SQL fila por fila
h2h_cols = ['h2h_wins_local','h2h_wins_away','h2h_draws']

for idx, row in df.iterrows():
    set_clause = ", ".join([f"{col}=%s" for col in h2h_cols])
    values = tuple(None if pd.isna(row[col]) else int(row[col]) for col in h2h_cols) + (row['match_id'],)
    sql = f"UPDATE clean_matches_features SET {set_clause} WHERE match_id=%s"
    cursor.execute(sql, values)
    
conn.commit()
cursor.close()
conn.close()

print("Columnas H2H actualizadas correctamente.")  