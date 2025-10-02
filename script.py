import os
import pandas as pd
from sqlalchemy import create_engine

# Get connection info from environment variables
pg_user = os.getenv("PG_USER")
pg_pass = os.getenv("PG_PASS")
pg_host = os.getenv("PG_HOST")
pg_db   = os.getenv("PG_DB")

mysql_user = os.getenv("MYSQL_USER")
mysql_pass = os.getenv("MYSQL_PASS")
mysql_host = os.getenv("MYSQL_HOST")
mysql_db   = os.getenv("MYSQL_DB")

# Build SQLAlchemy connection strings
pg_conn_str = f"postgresql+psycopg2://{pg_user}:{pg_pass}@{pg_host}/{pg_db}"
mysql_conn_str = f"mysql+pymysql://{mysql_user}:{mysql_pass}@{mysql_host}/{mysql_db}"

# Connect
pg_engine = create_engine(pg_conn_str)
mysql_engine = create_engine(mysql_conn_str)

# Example: read a table called 'source_table'
df = pd.read_sql("SELECT * FROM source_table", pg_engine)

# Write into MySQL (replace table with your destination name)
df.to_sql("dest_table", mysql_engine, if_exists="replace", index=False)

print("Data copied from PostgreSQL to MySQL successfully!")