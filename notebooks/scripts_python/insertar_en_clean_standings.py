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

# Leer raw_standings y tabla teams
standings = pd.read_sql("SELECT * FROM raw_standings", engine)
teams = pd.read_sql("SELECT * FROM teams", engine)

# Diccionario de normalización
team_mapping = {
    "Barcelona": "FC Barcelona",
    "Real Madrid": "Real Madrid CF",
    "Valencia": "Valencia CF",
    "Villarreal": "Villarreal CF",
    "Sevilla": "Sevilla FC",
    "Athletic Bilbao": "Athletic Club",
    "Atletico Madrid": "Atlético de Madrid",
    "Espanyol": "RCD Espanyol",
    "Osasuna": "CA Osasuna",
    "Sporting Gijon": "Real Sporting de Gijón",
    "Malaga": "Málaga CF",
    "Racing Santander": "Real Racing Club",
    "Real Zaragoza": "Real Zaragoza",
    "Levante": "Levante UD",
    "Real Sociedad": "Real Sociedad",
    "Getafe": "Getafe CF",
    "Mallorca":"RCD Mallorca",
    "Deportivo La Coruna": "RC Deportivo de La Coruña",
    "Hercules": "Hércules CF",
    "Almeria": "UD Almería",
    "Real Betis": "Real Betis Balompié",
    "Rayo Vallecano": "Rayo Vallecano",
    "Granada": "Granada CF",
    "Real Valladolid": "Real Valladolid CF",
    "Celta Vigo": "RC Celta de Vigo",
    "Elche": "Elche CF",
    "Eibar": "SD Eibar",
    "Cordoba": "Córdoba CF",
    "Las Palmas": "UD Las Palmas",
    "Deportivo Alaves": "Deportivo Alavés",
    "Leganes": "CD Leganés",
    "Girona": "Girona FC",
    "Huesca": "SD Huesca",
    "Cadiz": "Cádiz CF",
}

# Normalizar nombres
standings['team'] = standings['team'].replace(team_mapping)

# Detectar nombres sin mapeo
unmapped = set(standings['team'].unique()) - set(team_mapping.values())
if unmapped:
    print("Nombres sin mapeo (pueden necesitar agregarse al diccionario):")
    for team in unmapped:
        print("-", team)
else:

    # Transformar de formato ancho a largo
    week_cols = [f"week_{i}" for i in range(1, 39)]
    standings_long = standings.melt(
        id_vars=['team', 'season'],
        value_vars=week_cols,
        var_name='round',
        value_name='points'
    )

    # Limpiar columna round para que sea número
    standings_long['round'] = standings_long['round'].str.extract('(\d+)').astype(int)

    # Mapear team_name a team_id
    team_id_map = dict(zip(teams['team_name'], teams['team_id']))
    standings_long['team_id'] = standings_long['team'].map(team_id_map)

    # Seleccionar columnas finales
    clean_standings = standings_long[['team_id', 'season', 'round', 'points']].copy()

    # Insertar en clean_standings
    clean_standings.to_sql("clean_standings", engine, if_exists="append", index=False)
    print("Datos insertados en clean_standings correctamente.")