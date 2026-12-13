from pathlib import Path 
from week1_2_cleaning import clean_orders
from schemas.data_quality import clean_orders_schema

clean_orders=clean_orders.load_data(Path('data')/'clean_orders.csv')
clean_orders_schema.validate(clean_orders)