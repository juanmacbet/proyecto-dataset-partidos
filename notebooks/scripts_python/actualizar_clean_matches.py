import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
import mysql.connector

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

# Leer clean_matches y clean_positions
matches = pd.read_sql("SELECT * FROM clean_matches", engine)
positions = pd.read_sql("SELECT * FROM clean_positions", engine)

# Inicializar columnas
cols_to_init = [
    'local_coach_id','away_coach_id',
    'local_formation_id','away_formation_id',
    'local_prev_position','away_prev_position','result'
]
for col in cols_to_init:
    if col not in matches.columns:
        matches[col] = None

# Extraer entrenadores y formaciones sin NULLs
coaches = pd.concat([
    matches[['local_coach']].rename(columns={'local_coach':'coach_name'}),
    matches[['away_coach']].rename(columns={'away_coach':'coach_name'})
]).drop_duplicates().dropna(subset=['coach_name']).reset_index(drop=True)

formations = pd.concat([
    matches[['local_formation']].rename(columns={'local_formation':'formation_name'}),
    matches[['away_formation']].rename(columns={'away_formation':'formation_name'})
]).drop_duplicates().dropna(subset=['formation_name']).reset_index(drop=True)

# Insertar en tablas
coaches.to_sql("coaches", engine, if_exists="append", index=False)
formations.to_sql("formations", engine, if_exists="append", index=False)

# Leer IDs actualizados
coaches_db = pd.read_sql("SELECT * FROM coaches", engine)
formations_db = pd.read_sql("SELECT * FROM formations", engine)

# Crear diccionarios nombre -> id
coach_id_map = dict(zip(coaches_db['coach_name'], coaches_db['coach_id']))
formation_id_map = dict(zip(formations_db['formation_name'], formations_db['formation_id']))

# Asignar IDs usando map
matches['local_coach_id'] = matches['local_coach'].map(coach_id_map)
matches['away_coach_id'] = matches['away_coach'].map(coach_id_map)
matches['local_formation_id'] = matches['local_formation'].map(formation_id_map)
matches['away_formation_id'] = matches['away_formation'].map(formation_id_map)

# Calcular resultado del partido
def compute_result(row):
    if pd.isna(row['local_goals']) or pd.isna(row['away_goals']):
        return None
    if row['local_goals'] > row['away_goals']:
        return '1'
    elif row['local_goals'] < row['away_goals']:
        return '2'
    else:
        return 'X'

matches['result'] = matches.apply(compute_result, axis=1)

# Asignar posiciones previas
positions_lookup = positions.set_index(['team_id','season','round'])['position'].to_dict()

def get_prev_position(row, team_col):
    prev_round = row['round'] - 1
    key = (row[f'{team_col}_id'], row['season'], prev_round)
    return positions_lookup.get(key, None)

matches['local_prev_position'] = matches.apply(lambda row: get_prev_position(row, 'local_team'), axis=1)
matches['away_prev_position'] = matches.apply(lambda row: get_prev_position(row, 'away_team'), axis=1)

# Actualizar tabla clean_matches
update_cols = [
    'local_coach_id','away_coach_id',
    'local_formation_id','away_formation_id',
    'local_prev_position','away_prev_position','result'
]

sql = """
    UPDATE clean_matches
    SET local_coach_id=%s,
        away_coach_id=%s,
        local_formation_id=%s,
        away_formation_id=%s,
        local_prev_position=%s,
        away_prev_position=%s,
        result=%s
    WHERE match_id=%s
"""

for _, row in matches.iterrows():
    values = []
    for col in update_cols:
        val = row[col]
        # Convertir NaN de pandas a None para MySQL
        if pd.isna(val):
            val = None
        values.append(val)
    values.append(row['match_id'])
    cursor.execute(sql, tuple(values))

conn.commit()
cursor.close()
conn.close()

print("IDs de entrenadores, formaciones, posiciones previas y resultados actualizados correctamente en clean_matches.")
