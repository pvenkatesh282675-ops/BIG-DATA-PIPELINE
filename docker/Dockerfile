FROM apache/airflow:2.8.1-python3.10

USER root

# Install Java
RUN apt-get update && \
    apt-get install -y default-jdk && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Verify Java installed
RUN java -version

USER airflow

# Install pyspark + postgres driver
RUN pip install --no-cache-dir pyspark psycopg2-binary