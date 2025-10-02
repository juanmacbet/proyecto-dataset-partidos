import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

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

# Leer raw_matches y tabla teams
matches = pd.read_sql("SELECT * FROM raw_matches", engine)
teams = pd.read_sql("SELECT * FROM teams", engine)

# Crear diccionario de mapeo nombre -> team_id
team_id_map = dict(zip(teams['team_name'], teams['team_id']))

# Filtrar solo partidos de LaLiga
matches_laliga = matches[matches['competition'] == "LaLiga"].copy()

# Convertir formato de season de "2010" a "2010/2011"
matches_laliga['season'] = matches_laliga['season'].astype(str).apply(lambda x: f"{x}/{int(x)+1}")

# Asignar los IDs correctos
matches_laliga['local_team_id'] = matches_laliga['local_team'].map(team_id_map)
matches_laliga['away_team_id'] = matches_laliga['away_team'].map(team_id_map)

# Comprobar si hay equipos sin ID
missing_ids = matches_laliga[matches_laliga['local_team_id'].isna() | matches_laliga['away_team_id'].isna()]
if not missing_ids.empty:
    print("Atención: hay partidos con equipos sin ID asignado. Revisa estos nombres:")
    print(missing_ids[['local_team','away_team']])
else:
    # Preparar DataFrame para clean_matches
    clean_matches = matches_laliga.rename(columns={'date': 'match_date'}) \
        .assign(
            local_coach_id=None,
            away_coach_id=None,
            local_formation_id=None,
            away_formation_id=None,
            local_prev_position=None,
            away_prev_position=None,
            result=None
        )[[
            'season', 'round',
            'local_team', 'away_team',
            'local_coach', 'away_coach',
            'local_formation', 'away_formation',
            'local_goals', 'away_goals',
            'local_team_id', 'away_team_id',
            'local_coach_id', 'away_coach_id',
            'local_formation_id', 'away_formation_id',
            'local_prev_position', 'away_prev_position',
            'match_date', 'result'
        ]]

    # Insertar en clean_matches
    clean_matches.to_sql("clean_matches", engine, if_exists="append", index=False)
    print("Datos insertados en clean_matches correctamente.")






