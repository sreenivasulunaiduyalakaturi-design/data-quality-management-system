"""Store and query cleaned data in SQLite."""
import sqlite3
import pandas as pd


class DataStore:
    def __init__(self, db_path: str = "output/data.db"):
        self.db_path = db_path

    def save(self, df: pd.DataFrame, table: str) -> None:
        with sqlite3.connect(self.db_path) as conn:
            df.to_sql(table, conn, if_exists="replace", index=False)

    def query(self, sql: str) -> pd.DataFrame:
        with sqlite3.connect(self.db_path) as conn:
            return pd.read_sql_query(sql, conn)

    def tables(self) -> list:
        df = self.query("SELECT name FROM sqlite_master WHERE type='table'")
        return df["name"].tolist()
