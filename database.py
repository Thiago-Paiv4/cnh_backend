# database.py
import sqlite3
from pathlib import Path

DB_PATH = Path("cnhs_sem_orm.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # permite acessar colunas por nome
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS cnhs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nome TEXT NOT NULL,
            primeira_habilitacao TEXT NOT NULL,
            nascimento_data TEXT NOT NULL,
            nascimento_local TEXT NOT NULL,
            uf_nascimento TEXT NOT NULL,

            emissao TEXT NOT NULL,
            validade TEXT NOT NULL,

            identidade INTEGER NOT NULL,
            emissor TEXT NOT NULL,

            cpf TEXT NOT NULL,
            registro INTEGER NOT NULL,

            categoria TEXT NOT NULL,
            nacionalidade TEXT NOT NULL,

            filiacao1 TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()
