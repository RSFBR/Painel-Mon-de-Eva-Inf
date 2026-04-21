import requests
import io
import pandas as pd
import logging
from pathlib import Path

# project_id = "1eecff57-0966-422c-aeed-e3bd522c98ac"
# token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJSZW5hbiBGcmVpdGFzIiwidHlwZSI6ImFwaV9rZXkiLCJleHAiOjE3NzkzMTA3OTd9.Bp7E9b0-6xRN170SaUThaAOTpZJNhr6xciXdNED4S24"

# Configuração de log estruturado
Path("logs").mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

REQUIRED_COLUMNS = ["log_id","timestamp","ip_address","http_method","endpoint","status_code","response_time_ms","user_agent"]  # ajuste conforme seu schema

def fetch_dataset(project_id: str, token: str) -> str:
    url = f"https://api.datamission.com.br/projects/{project_id}/dataset?format=csv"
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    df = pd.read_csv(io.StringIO(response.text))

    # Validação de schema
    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        logging.error(f"Schema inválido. Colunas faltando: {missing}")
    else:
        logging.info("Schema válido.")

    Path("data/raw").mkdir(parents=True, exist_ok=True)
    df.to_csv(f"data/raw/{project_id}.csv", index=False)

    return df

def transform_dataset(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna()
    df.columns = [c.lower().strip() for c in df.columns]

    Path("data/processed").mkdir(parents=True, exist_ok=True)
    df.to_csv("data/processed/cleaned.csv", index=False)

    return df

    # directory = f"storage"
    # filename = f"dataset_{project_id}.csv"

    # # Salva o arquivo localmente
    # with open(os.path.join(directory,filename), "wb") as file:
    #     file.write(response.content)
    
    # return filename