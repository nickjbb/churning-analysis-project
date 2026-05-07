import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv('USERNAME')
PASSWORD = os.getenv('PASSWORD')
DEV_TYPE = os.getenv('DEV_TYPE')
DATABASE_NAME = os.getenv('DATABASE_NAME')

df = pd.read_csv('data_sources/Churn_Modelling.csv')

engine = create_engine(f'mysql+mysqlconnector://{USERNAME}:{PASSWORD}@{DEV_TYPE}/{DATABASE_NAME}')

df.to_sql('churn_data', con=engine, index=False, if_exists='append')
