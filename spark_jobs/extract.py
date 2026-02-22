from spark_jobs.spark_session import get_spark_session

def extract_data():
    spark = get_spark_session("ExtractJob")

    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv("/opt/airflow/data/raw_data.csv")
    )

    df.write.mode("overwrite").parquet("/opt/airflow/data/extracted_data")

    spark.stop()