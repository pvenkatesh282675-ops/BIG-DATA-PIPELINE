from spark_jobs.spark_session import get_spark_session

def main():
    spark = get_spark_session("CheckOutput")

    df = spark.read.parquet("data/final_output.parquet")

    # Force output to CSV for visibility
    df.coalesce(1).write.mode("overwrite").csv(
        "data/debug_output", header=True
    )

    print("✅ Output written to data/debug_output")

    spark.stop()

if __name__ == "__main__":
    main()