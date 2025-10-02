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

# --- Cargar tabla ---
df = pd.read_sql("SELECT * FROM clean_matches_features ORDER BY match_date, match_id", engine)

# --- Limpiar y convertir tipos ---
df['season'] = df['season'].astype(str).str.strip()
df['round'] = pd.to_numeric(df['round'], errors='coerce').fillna(0).astype(int)
df['local_prev_position'] = pd.to_numeric(df['local_prev_position'], errors='coerce')
df['away_prev_position'] = pd.to_numeric(df['away_prev_position'], errors='coerce')

# --- Ver cuántos NULLs hay antes de limpiar ---
print("Antes de limpiar:")
print("Local prev_position NULLs:", df['local_prev_position'].isna().sum())
print("Away prev_position NULLs:", df['away_prev_position'].isna().sum())

# --- Crear máscaras ---
mask_round1_local = (df['round'] == 1) & df['local_prev_position'].isna()
mask_round1_away  = (df['round'] == 1) & df['away_prev_position'].isna()
mask_recent_local = (df['round'] >= 2) & (df['season'].isin(['2023/2024','2024/2025'])) & df['local_prev_position'].isna()
mask_recent_away  = (df['round'] >= 2) & (df['season'].isin(['2023/2024','2024/2025'])) & df['away_prev_position'].isna()

# --- Cuántas filas cumplen cada condición ---
print("Filas Round 1 Local NA:", mask_round1_local.sum())
print("Filas Round 1 Away NA:", mask_round1_away.sum())
print("Filas Recientes Local NA:", mask_recent_local.sum())
print("Filas Recientes Away NA:", mask_recent_away.sum())

# --- Mostrar algunas filas problemáticas ---
print("\nEjemplo de filas problemáticas:")
print(df.loc[mask_round1_local | mask_round1_away | mask_recent_local | mask_recent_away, 
             ['match_id', 'season', 'round', 'local_prev_position', 'away_prev_position']].head(20))

# --- Aplicar reemplazos de prueba (solo en pandas) ---
df.loc[mask_round1_local, 'local_prev_position'] = 0
df.loc[mask_round1_away,  'away_prev_position'] = 0
df.loc[mask_recent_local, 'local_prev_position'] = -1
df.loc[mask_recent_away,  'away_prev_position'] = -1

# --- Verificar después de aplicar ---
print("\nDespués de limpiar:")
print("Local prev_position NULLs:", df['local_prev_position'].isna().sum())
print("Away prev_position NULLs:", df['away_prev_position'].isna().sum())
print(df.loc[(df['local_prev_position'].isin([0,-1])) | (df['away_prev_position'].isin([0,-1])),
             ['match_id','season','round','local_prev_position','away_prev_position']].head(20))