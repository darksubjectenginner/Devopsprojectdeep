import os
import psycopg2
from fastapi import FastAPI


app = FastAPI()


def get_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "devopsdb"),
        user=os.getenv("DB_USER", "devops"),
        password=os.getenv("DB_PASSWORD", "devops-secret"),
    )


@app.get("/")
def root():
    return {"status": "ok", "service": "devops-projectdeep"}


@app.get("/health")
def health():
    return {"health": "healthy"}


@app.get("/db-check")
def db_check():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()[0]
        cur.close()
        conn.close()
        return {"db": "connected", "version": version}
    except Ecxeption as e:
        return {"db": "error", "detail": str(e)}

    finally:
        if conn:
            conn.close()
