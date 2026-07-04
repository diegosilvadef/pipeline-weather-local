from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

load_dotenv("../config/.env")

user     = os.getenv("USER")
database = os.getenv("DATABASE")
password = os.getenv("PASSWORD")
host     = "host.docker.internal"

# Criando a conexão
def get_engine():
    logging.info(f"→ Conectando em {host}:5432/{database}")
    return create_engine(
        f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:5432/{database}"
    )
engine = get_engine()

# Carregando os dados
def load_weather_data(table_target: str, df):
    try:
        df.to_sql(
            name=table_target,
            con=engine,
            if_exists='append',
            index=False
        )

        logging.info("✅ Dados carregados com sucesso!")
        logging.info(f"Total de registros carregados: {len(df)}")

    except Exception as e:
        logging.error("❌ Dados NÃO foram carregados.")
        logging.exception(e)