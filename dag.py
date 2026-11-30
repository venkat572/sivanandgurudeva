
"""A DAG for creating a GCS bucket and BigQuery dataset."""

import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.bash import BashOperator

default_args = {
    'start_date': datetime.datetime(2026, 1, 1),
    'retries': 2,
    'retry_delay': datetime.timedelta(minutes=4),
}

dag = DAG(
    dag_id='Dummy_var',
    default_args=default_args,
    description='GCS bucket and BigQuery dataset creation DAG',
    schedule='*/12 * * * *',
    catchup=False,
)

dummy_start = EmptyOperator(
    task_id='dummy_start',
    dag=dag
)

t1 = BashOperator(
    task_id='bucket_create',
    bash_command='gsutil mb gs://airflow_bucketvenkat_{{ ds_nodash }}',
    dag=dag
)

t2 = BashOperator(
    task_id='dataset_create',
    bash_command='bq mk --dataset airflow_datasetvenkat_{{ ds_nodash }}',
    dag=dag
)

dummy_end = EmptyOperator(
    task_id='dummy_end',
    dag=dag
)

dummy_start >> t1 >> t2 >> dummy_end
