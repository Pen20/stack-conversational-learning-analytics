import os
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
from dotenv import load_dotenv
from databricks import sql
from databricks.sdk.core import Config

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

def get_connection():
    config = Config()

    return sql.connect(
        server_hostname=urlparse(config.host).hostname,
        http_path=(
            "/sql/1.0/warehouses/"
            + os.environ["DATABRICKS_WAREHOUSE_ID"]
        ),
        credentials_provider=lambda: config.authenticate,
    )


def execute_query(query: str) -> pd.DataFrame:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)

            columns = [
                column[0] for column in cursor.description
            ]

            return pd.DataFrame(
                cursor.fetchall(),
                columns=columns,
            )
