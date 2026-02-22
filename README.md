# Big Data Pipeline using PySpark, Airflow, and Docker

## Overview
This project demonstrates a scalable Big Data ETL pipeline.

## Tech Stack
- Python
- PySpark
- Apache Airflow
- Docker
- SQL

## Pipeline Flow
Raw Data → PySpark ETL → Airflow Orchestration → Output Data

## How to Run
1. docker compose up
2. Open Airflow UI at http://localhost:8080
3. Trigger DAG: bigdata_pipeline