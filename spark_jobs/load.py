from spark_jobs.spark_session import get_spark_session

def load_data():
    spark = get_spark_session("LoadJob")

    df = spark.read.parquet("/opt/airflow/data/transformed_data")

    df.show()

    df.write.mode("overwrite").parquet("/opt/airflow/data/final_output")

    spark.stop()