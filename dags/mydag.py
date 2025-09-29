from airflow.sdk import dag
from pendulum import datetime

@dag(schedule="@daily", 
     start_date=datetime(2025, 9, 29), 
     tags=["example"], 
     description="Test DAG", 
     max_consecutive_failures=3,
     )
def my_dag():
    pass

my_dag()