from airflow import DAG
from airflow.operators import PythonOperator
from steps.churn import extract, transform, load
from steps.messages import send_telegram_success_message, send_telegram_failure_message

with DAG(
    dag_id='alt_churn',
    schedule='@once',
    start_date=pendulum.datetime(2024, 2, 1, tz="UTC"),
    catchup=False,
    tags=["ETL"],
    on_success_callback=send_telegram_success_message,
    on_failback_callback=send_telegram_failure_messagee) as dag:
)
extract_step = PythonOperator(task_id='extract', python_callable=extract)
transform_step = PythonOperator(task_id='transform', python_callable=transform)
load_step = PythonOperator(task_id='load', python_callable=load)
