"""
Simple Airflow DAG skeleton for the university architecture requirement.
It validates documents and triggers ingestion. This file is included as a reference.
"""
from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="ucl_rag_ingestion",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    tags=["rag", "football", "champions-league"],
):
    validate = BashOperator(
        task_id="validate_documents",
        bash_command="python validation/validate_docs.py",
    )
    ingest = BashOperator(
        task_id="ingest_documents",
        bash_command="python scripts/ingest.py",
    )
    validate >> ingest
