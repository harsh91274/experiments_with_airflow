# from airflow.decorators import dag
from airflow.decorators import task, dag 
from pendulum import datetime

default_args = {
    'retries': 3,
}

@task
def task_a():
    print("Task A is executed")

@task
def task_b():
    print("Task B is executed")

@task
def task_c():
    print("Task C is executed")

@task
def task_d():
    print("Task D is executed")

@dag(
    schedule="@daily",
    start_date=datetime(2025, 9, 29),
    tags=["example"],
    description="Test DAG",
    default_args=default_args,
)
def my_dag():
    # task_a()

    task_a()>>task_b()>>[task_c()>>task_d()]

my_dag()