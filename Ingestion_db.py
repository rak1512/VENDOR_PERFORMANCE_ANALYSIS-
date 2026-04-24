import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename ="logs/ingestion_db.log",
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode="a"
)
USER = 'postgres'
PASS = 'Kriwa123'
HOST = 'localhost'
PORT = '5432'
DB_NAME = 'inventory'
engine = create_engine(f'postgresql://{USER}:{PASS}@{HOST}:{PORT}/{DB_NAME}')
def ingest_db(df, table_name, engine):
    # This remains the same
    df.to_sql(table_name, con=engine, if_exists='replace', index=False, chunksize=10000)
folder_path = r'C:\Users\ak_pa\Downloads\data\data'
def load_raw_data():
    #this function will load CSV as dataframe and ingest into db
    start =time.time()
    for file in os.listdir(folder_path):
        if '.csv' in file:
            file_path = os.path.join(folder_path, file)
            df = pd.read_csv(file_path)
            logging.info(f'Ingesting {file} in db')
            print(f"Uploading {file} {df.shape}")
            ingest_db(df, file[:-4], engine)
        end = time.time()
        total_time = (end - start)/60
        logging.info('-----------------Ingestion Complete-------------')
        logging.info(f'\nTotal TimeTaken : {total_time} minutes')
    logging.info('All tables are ingested.')
if __name__ == '__main__':
    load_raw_data()