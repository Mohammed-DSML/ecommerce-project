
import pandas as pd
from week1_2_cleaning.merge_all import equal_or_greater_than_zero ,no_duplicates

def test_removes_negative_value():
	df=pd.DataFrame({'order_id':[1,2,3],'total_payment':[0,-1,None]})
	result=equal_or_greater_than_zero(df,'total_payment')
	assert len(result)==1


def test_no_duplicates():
	df=pd.DataFrame({'order_id':[1,1,3],'customer_id':['a','a','c']})
	uniqueness_df=no_duplicates(df,'order_id','customer_id')
	assert  len(uniqueness_df)==2
	assert not uniqueness_df.duplicated(subset=['order_id', 'customer_id']).any()