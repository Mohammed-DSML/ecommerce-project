
import pandera.pandas as pa
from pandera.pandas import Column,Check,DataFrameSchema

clean_orders_schema= DataFrameSchema(
	{
	'order_id': Column(str,nullable=False,unique=True),
	'delivery_days': Column('Int64',Check.ge(0),nullable=True,coerce=True)
	},
	
	)