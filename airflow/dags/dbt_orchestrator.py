from airflow import DAG
import sys
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount
from datetime import datetime, timedelta

    
default_args={
    'description': 'A DAG to orchestrate data',
    'start_date': datetime(2025,12,22),
    'catchup': False,
}

dag = DAG(
    dag_id = 'weather-dbt-orchestrator',
    default_args=default_args,
    schedule = timedelta(minutes=5)
)

with dag:
    
    task2 = DockerOperator(
        task_id='transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app',
        mounts=[
            Mount(
                source='/home/ubuntu/airflow_dbt_postgres/weather-data-project/dbt/my_project',
                target='/usr/app',
                type='bind'
            ),
            Mount(
                source='/home/ubuntu/airflow_dbt_postgres/weather-data-project/dbt/profiles.yml',
                target='/root/.dbt/profiles.yml',
                type='bind'
            ),
        ],
        network_mode='weather-data-project_my-network',
        docker_url='unix:///var/run/docker.sock',
        auto_remove='success'
    )
