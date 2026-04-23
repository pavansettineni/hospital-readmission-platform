from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta
import sys
sys.path.insert(0, '/Users/pavankumarsettineni/Documents/Job hunt/hospital-readmission-platform')

from ingestion.fetch_cms_data import fetch_cms_data, load_to_s3
from ingestion.load_to_snowflake import read_from_s3, load_to_snowflake

default_args = {
    'owner': 'pavan',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
    'email_on_failure': False
}

with DAG(
    dag_id='hrrp_readmission_pipeline',
    default_args=default_args,
    description='End to end CMS hospital readmission risk pipeline',
    schedule='@weekly',
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    fetch_data = PythonOperator(
        task_id='fetch_cms_data',
        python_callable=lambda: load_to_s3(fetch_cms_data())
    )

    load_snowflake = PythonOperator(
        task_id='load_to_snowflake',
        python_callable=lambda: load_to_snowflake(read_from_s3())
    )

    run_dbt = BashOperator(
        task_id='run_dbt_models',
        bash_command='/Users/pavankumarsettineni/.pyenv/versions/3.11.8/bin/dbt run --project-dir /Users/pavankumarsettineni/Documents/Job\\ hunt/hospital-readmission-platform/dbt/hrrp_dbt --profiles-dir /Users/pavankumarsettineni/.dbt'
    )

    test_dbt = BashOperator(
        task_id='test_dbt_models',
        bash_command='/Users/pavankumarsettineni/.pyenv/versions/3.11.8/bin/dbt test --project-dir /Users/pavankumarsettineni/Documents/Job\\ hunt/hospital-readmission-platform/dbt/hrrp_dbt --profiles-dir /Users/pavankumarsettineni/.dbt'
    )

    fetch_data >> load_snowflake >> run_dbt >> test_dbt