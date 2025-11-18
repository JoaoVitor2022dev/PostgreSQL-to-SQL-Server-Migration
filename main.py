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

# Migrar tabela dop schema sales
tabelas = ['customers', 'funnel', 'products', 'stores']

for tabela in tabelas:
    df = pd.read_sql(f"SELECT * FROM sales.{tabela}", conn_postgres)

    df.to_sql(tabela, engine_sqlserver, if_exists='replace', index=False)
    
    print(f"{tabela}: {len(df)} registros")


# Migrar tabelas do schema temp_tables
tabelas_temp = [
    'customers_age',
    'duplicados',
    'ibge_genders',
    'products_2',
    'profissoes',
    'regions',
    'tabela_1',
    'tabela_2'
]

for tabela in tabelas_temp:

    df = pd.read_sql(f"SELECT * FROM temp_tables.{tabela}", conn_postgres)
    
    df.to_sql(tabela, engine_sqlserver, if_exists='replace', index=False)
    
    print(f"✅ {tabela}: {len(df)} registros")

conn_postgres.close()

engine_sqlserver.dispose()