import pandas as pd
import psycopg2
from sqlalchemy import create_engine
from os import getenv

# Conexões
conn_postgres = psycopg2.connect(
    host=getenv('PG_HOST'),
    database=getenv('PG_DB'),
    user=getenv('PG_USER'),
    password=getenv('PG_PASS'),
    port=getenv('PG_PORT')
)

engine_sqlserver = create_engine(getenv('SQL_SERVER'))

# Migrar tudo
tabelas = ['customers', 'funnel', 'products', 'stores']

for tabela in tabelas:
    df = pd.read_sql(f"SELECT * FROM sales.{tabela}", conn_postgres)

    df.to_sql(tabela, engine_sqlserver, if_exists='replace', index=False)
    
    print(f"✅ {tabela}: {len(df)} registros")

conn_postgres.close()

engine_sqlserver.dispose()