import duckdb as db
import numpy as np
from src.generators.dimensions.dim_user import generate_users
from src.generators.dimensions.dim_product import generate_products
from src.generators.dimensions.dim_event_type import generate_event_types
from src.generators.dimensions.dim_date import generate_dates
from src.snowflake_setup.create_snowflake_tables import create_snowflake_bronze_tables
from dotenv import load_dotenv
from src.storage.adls_upload import upload_to_adls
from src.storage.adls_to_snowflake_upload import upload_from_adls_to_snowflake
from src.run_dbt.run_dbt import run_dbt_models
from src.generators.dimensions.dim_plan import generate_dim_plan
from src.generators.dimensions.dim_wallet import generate_list_of_wallets
from src.generators.facts.facts_tables import generate_facts
from src.generators.facts.fact_wallet_balance import generate_wallet_balance
from src.generators.dimensions.dim_transaction_type import generate_transaction_types
from src.config.paths import DB_DIR, FINFLOW_DB_PATH
from src.Tests.validator.validate_raw_data import validate_data_frames
from src.logic.EventContext import load_event_context

load_dotenv()

def create():
    #create_snowflake_bronze_tables()
    DB_DIR.mkdir(parents=True, exist_ok=True)
    with db.connect(FINFLOW_DB_PATH) as conn:
        #tables = conn.execute("""SELECT table_name FROM information_schema.tables WHERE table_schema = 'main' AND table_type = 'BASE TABLE' """).fetchall()

        #for (table_name,) in tables:
            #conn.execute(f'DROP TABLE IF EXISTS "{table_name}" CASCADE')
        
        
        context = load_event_context(conn)
        generate_dates(conn)
        generate_products(conn)
        generate_event_types(conn)
        generate_transaction_types(conn)
        generate_dim_plan(conn)
        generate_users(conn,5_000)
        generate_list_of_wallets(conn)
        generate_wallet_balance(conn)
        generate_facts(conn,context, 10_000_000)
        #validate_data_frames(conn)

    
    
    #upload_to_adls()
    #upload_from_adls_to_snowflake()
    #run_dbt_models()


create()
