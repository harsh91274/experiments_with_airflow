from airflow.decorators import task, dag 
from pendulum import datetime


@dag(
    schedule="@daily",
    start_date=datetime(2025, 1, 1),
    tags=["data_engineering"],
    description="DAG to check data",
)
def check_dag():

    @task.bash
    def create_file():
        return 'echo "Hi there!" > /tmp/dummy'
    
    @task.bash
    def check_file_exits():
        return 'test -f /tmp/dummy'
    
    @task
    def read_file():
        print (open('/tmp/dummy','rb').read())

    create_file()>>check_file_exits()>>read_file()

check_dag()