from spark_jobs.spark_session import get_spark_session
from pyspark.sql.functions import col, sum

def transform_data():
    spark = get_spark_session("TransformJob")

    df = spark.read.parquet("/opt/airflow/data/extracted_data")

    result = (
        df.groupBy("category")
        .agg((sum(col("price") * col("quantity"))).alias("total_sales"))
    )

    result.write.mode("overwrite").parquet("/opt/airflow/data/transformed_data")

    spark.stop()