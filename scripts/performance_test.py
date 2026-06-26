import time

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count


def main():

    print("=" * 50)
    print("Spark Performance Test")
    print("=" * 50)

    start_time = time.time()

    spark = (
        SparkSession.builder
        .appName("Performance Test")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    print("\nLoading dataset...")

    load_start = time.time()

    movies = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv("data/movies_large.csv")
    )

    movies.cache()
    movies.count()

    load_end = time.time()

    print(f"Dataset loaded in {load_end - load_start:.2f} seconds")

    print("\nRunning analysis...")

    analysis_start = time.time()

    movies.groupBy("genre").agg(count("*").alias("Movies")).show()

    movies.select(avg("score")).show()

    analysis_end = time.time()

    print(f"Analysis completed in {analysis_end - analysis_start:.2f} seconds")

    total_time = time.time() - start_time

    print(f"\nTotal execution time: {total_time:.2f} seconds")

    spark.stop()

    print("\nPerformance test completed successfully.")


if __name__ == "__main__":
    main()