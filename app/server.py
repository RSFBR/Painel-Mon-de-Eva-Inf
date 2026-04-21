from fastapi import FastAPI, HTTPException
import pandas as pd
from app.pipeline import fetch_dataset, transform_dataset

app = FastAPI(title="Ingestão automatizada de dados via API")

#Para testar no FASTAPI
# http://127.0.0.1:8000/ingest/1eecff57-0966-422c-aeed-e3bd522c98ac?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJSZW5hbiBGcmVpdGFzIiwidHlwZSI6ImFwaV9rZXkiLCJleHAiOjE3NzkzMTA3OTd9.Bp7E9b0-6xRN170SaUThaAOTpZJNhr6xciXdNED4S24

# Endpoint para disparar ingestão
@app.get("/ingest/{project_id}")
def ingest(project_id: str, token: str):
    try:
        df = fetch_dataset(project_id, token)
        transformed = transform_dataset(df)
        return {"rows": len(transformed), "columns": list(transformed.columns)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Endpoint para disparar ingestão
@app.get("/dataset/{project_id}")
def get_dataset(project_id: str):
    try:
        df = pd.read_csv(f"data/processed/cleaned.csv")
        return df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Endpoint de saúde
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Endpoint para disparar ingestão
# @app.get("/ingest/{project_id}")
# def ingest(project_id: str, token: str):
#     try:
#         filename = fetch_dataset(project_id, token)
#         return {"status": "success", "file": filename}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))