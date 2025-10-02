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

# Leer raw_matches y filtrar LaLiga
matches = pd.read_sql("SELECT * FROM raw_matches WHERE competition='LaLiga'", engine)

# Obtener lista única de equipos
teams_local = matches[['local_team']].rename(columns={'local_team':'team_name'})
teams_away = matches[['away_team']].rename(columns={'away_team':'team_name'})
teams = pd.concat([teams_local, teams_away]).drop_duplicates().reset_index(drop=True)

# Insertar en tabla teams
# ------------------------------
teams.to_sql("teams", engine, if_exists="append", index=False)
print("Tabla teams actualizada con equipos de LaLiga.")