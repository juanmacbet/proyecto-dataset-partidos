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

# Limpiar tipos
df['season'] = df['season'].astype(str).str.strip()
df['round'] = pd.to_numeric(df['round'], errors='coerce').fillna(0).astype(int)
df['local_prev_position'] = pd.to_numeric(df['local_prev_position'], errors='coerce').astype('Int64')
df['away_prev_position'] = pd.to_numeric(df['away_prev_position'], errors='coerce').astype('Int64')

# Reemplazos de prev_position 
# (Round 1 → 0)
df.loc[(df['round'] == 1) & df['local_prev_position'].isna(), 'local_prev_position'] = 0
df.loc[(df['round'] == 1) & df['away_prev_position'].isna(), 'away_prev_position'] = 0

# (Round >=2 y temporadas 2023/2024 y 2024/2025 → -1)
mask_recent = (df['round'] >= 2) & (df['season'].isin(['2023/2024', '2024/2025']))
df.loc[mask_recent & df['local_prev_position'].isna(), 'local_prev_position'] = -1
df.loc[mask_recent & df['away_prev_position'].isna(), 'away_prev_position'] = -1

# Calculo de diferencia de posiciones previas
def calc_diff_prev(row):
    if pd.notna(row['local_prev_position']) and pd.notna(row['away_prev_position']):
        if row['local_prev_position'] >= 1 and row['away_prev_position'] >= 1:
            return row['local_prev_position'] - row['away_prev_position']
    return None

df['diff_prev_position'] = df.apply(calc_diff_prev, axis=1)

# Posiciones final de la temporada anterior
df_positions = pd.read_sql("SELECT * FROM clean_positions", engine)

# Encontrar la última jornada de cada equipo por temporada
df_last_round = df_positions.groupby(['team_id', 'season']).agg(last_round=('round','max')).reset_index()

# Merge para obtener posición final de cada temporada
df_last_pos = df_last_round.merge(df_positions, 
                                  left_on=['team_id','season','last_round'], 
                                  right_on=['team_id','season','round'],
                                  how='left')[['team_id','season','position']]

# Crear diccionario (team_id, season) -> position
last_season_dict = {(row['team_id'], row['season']): row['position'] for _, row in df_last_pos.iterrows()}

# Función para obtener posición final de temporada anterior
def get_last_season_position(row, team_col):
    season_current = row['season']
    if season_current in ["2010/2011", "2024/2025"]:
        return 0  # no existe temporada anterior
    try:
        year_start = int(season_current.split("/")[0])
        season_prev = f"{year_start-1}/{year_start}"
    except:
        return None
    team = row[team_col]
    pos = last_season_dict.get((team, season_prev), None)
    if pos is None:
        return -3  # recién ascendido
    return pos

df['local_last_season_position'] = df.apply(lambda row: get_last_season_position(row,'local_team_id'), axis=1)
df['away_last_season_position'] = df.apply(lambda row: get_last_season_position(row,'away_team_id'), axis=1)

# Actualizar tabla en SQL fila por fila
update_cols = [
    'local_prev_position', 
    'away_prev_position', 
    'diff_prev_position', 
    'local_last_season_position', 
    'away_last_season_position'
]

for idx, row in df.iterrows():
    set_clause = ", ".join([f"{col}=%s" for col in update_cols])
    values = tuple(None if pd.isna(row[col]) else row[col] for col in update_cols) + (row['match_id'],)
    sql = f"UPDATE clean_matches_features SET {set_clause} WHERE match_id=%s"
    cursor.execute(sql, values)

conn.commit()
cursor.close()
conn.close()

print("Columnas de posiciones previas y temporada anterior actualizadas correctamente.")