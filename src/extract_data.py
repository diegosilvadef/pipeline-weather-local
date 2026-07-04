import requests
import json
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv("config/.env")

api_key = os.getenv("API_KEY")

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# url = f'https://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={api_key}'

def extract_weather_data(url: str) -> list:
    # Fazendo a requisição do conteudo
    response = requests.get(url)

    # Convertendo o resultado para um formato mais ideal de trabalhar
    data = response.json()

    # Verificando o retorno
    if response.status_code != 200:
        logging.error("Falha na requisição")
        return []

    if not data:
        logging.warn("Não há dados coletados")
        return []

    # Configurando o caminho onde os dados serão salvos
    output_path = 'data/weather_data.json'
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)

    # Salvando o conteudo
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)

    logging.info(f"Arquivo salvo em: {output_path}")
    return True

# extract_weather_data(url)
