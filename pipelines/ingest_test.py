

import pandas as pd
import os
from dotenv import load_dotenv
load_dotenv()
from sqlalchemy import create_engine
from tqdm.auto import tqdm
from retrying import retry

year = 2021
month = 1
table_name = 'yellow_taxi_data'

@retry(wait_fixed=10000, stop_max_attempt_number=5)
def get_engine():
    try:
        postgres_user = os.getenv('pg_user')
        postgres_password = os.getenv('pg_password')
        postgres_host = os.getenv('pg_host')
        postgres_port = 5432
        postgres_db = os.getenv('pg_db')


        engine = create_engine(f'postgresql://{postgres_user}:{postgres_password}@{postgres_host}:{postgres_port}/{postgres_db}')
        return engine
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        raise

pg_engine = get_engine()

def run():
    prefix ='https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow'
    url = f'{prefix}/yellow_tripdata_{year}-{month:02d}.csv.gz'
    url


    df = pd.read_csv(url)


    #changing the data types of columns and assigning the appropriate data types for each column
    dtype = {
        "VendorID": "Int64",
        "passenger_count": "Int64",
        "trip_distance": "float64",
        "RatecodeID": "Int64",
        "store_and_fwd_flag": "string",
        "PULocationID": "Int64",
        "DOLocationID": "Int64",
        "payment_type": "Int64",
        "fare_amount": "float64",
        "extra": "float64",
        "mta_tax": "float64",
        "tip_amount": "float64",
        "tolls_amount": "float64",
        "improvement_surcharge": "float64",
        "total_amount": "float64",
        "congestion_surcharge": "float64"
    }

    parse_dates = [
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime"
    ]

    df = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates
    )

    


    chunksize = 100000
    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator =True,
        chunksize=chunksize
    )

    first = True
    for df_chunk in tqdm(df_iter):
        if first:
            df.head(0).to_sql(name=table_name, con=pg_engine, if_exists='replace')

            first=False
        
        df_chunk.to_sql(name=table_name, con=pg_engine, if_exists='append')

if __name__ == '__main__':
    get_engine()
    run()
