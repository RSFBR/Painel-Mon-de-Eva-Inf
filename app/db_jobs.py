from sqlalchemy import create_engine, text
from pathlib import Path

def run_sql_job(sql_file: str, db_url: str = "sqlite:///data/dataset.db"):
    """Executa um job SQL a partir de um arquivo .sql"""
    engine = create_engine(db_url)
    with engine.connect() as conn:
        sql_path = Path("sql") / sql_file
        with open(sql_path, "r", encoding="utf-8") as f:
            query = f.read()
        conn.execute(text(query))
        conn.commit()
    print(f"Job {sql_file} executado com sucesso!")

# Exemplo de uso:
# run_sql_job("cleaning.sql")
# run_sql_job("typing.sql")
# run_sql_job("aggregation.sql")
