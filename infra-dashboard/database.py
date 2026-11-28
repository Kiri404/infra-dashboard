import sqlite3
from datetime import datetime
import pandas as pd

DB_PATH = "system_metrics.db"


def get_connection(db_path=DB_PATH):
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=DB_PATH):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu_percent REAL,
            ram_percent REAL,
            cpu_temp REAL,
            gpu_usage REAL,
            gpu_temp REAL
        )
    """)

    # Migração automática caso a tabela já exista sem as novas colunas
    new_columns = {
        "cpu_temp": "REAL",
        "gpu_usage": "REAL",
        "gpu_temp": "REAL",
    }

    cursor.execute("PRAGMA table_info(metrics)")
    existing_cols = {row["name"] for row in cursor.fetchall()}

    for col_name, col_type in new_columns.items():
        if col_name not in existing_cols:
            cursor.execute(f"ALTER TABLE metrics ADD COLUMN {col_name} {col_type}")

    conn.commit()
    conn.close()


def save_metric(
    cpu_percent,
    ram_percent,
    cpu_temp=None,
    gpu_usage=None,
    gpu_temp=None,
    db_path=DB_PATH,
):
    conn = get_connection(db_path)
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        """
        INSERT INTO metrics (
            timestamp, cpu_percent, ram_percent, cpu_temp, gpu_usage, gpu_temp
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        (timestamp, cpu_percent, ram_percent, cpu_temp, gpu_usage, gpu_temp),
    )

    conn.commit()
    conn.close()


def load_metrics(limit=20, db_path=DB_PATH):
    conn = get_connection(db_path)
    df = pd.read_sql_query(
        f"SELECT * FROM metrics ORDER BY id DESC LIMIT {int(limit)}",
        conn,
    )
    conn.close()
    return df