from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from etl_script import run_etl

default_args = {
    'owner': 'airflow',
    'start_date': days_ago(1),
}

dag = DAG(
    'weather_etl_dag',
    default_args=default_args,
    description='ETL weather data to Postgres',
    schedule_interval=None,
    catchup=False
)

etl_task = PythonOperator(
    task_id='execute_etl_task',
    python_callable=run_etl,
    dag=dag
)
