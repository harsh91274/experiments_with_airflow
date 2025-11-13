FROM quay.io/astronomer/astro-runtime:13.2.0
# RUN pip install apache-airflow-sdk
# syntax=quay.io/astronomer/airflow-extensions:latest
RUN python -m venv dbt_venv && source dbt_venv/bin/activate && pip install --no-cache-dir dbt-snowflake && deactivate
