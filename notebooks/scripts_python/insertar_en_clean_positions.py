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

# Leer clean_standings
standings = pd.read_sql("SELECT * FROM clean_standings", engine)

# Calcular posiciones por jornada
standings['position'] = standings.groupby(['season', 'round'])['points'] \
                                 .rank(method='min', ascending=False) \
                                 .astype(int)

# Seleccionar columnas finales
clean_positions = standings[['team_id', 'season', 'round', 'position']].copy()

# Insertar en clean_positions
clean_positions.to_sql("clean_positions", engine, if_exists="append", index=False)

print("Datos insertados en clean_positions correctamente.")