from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count, desc


def create_spark_session():
    spark = (
        SparkSession.builder
        .appName("Movie Analytics")
        .getOrCreate()
    )

    return spark


def load_dataset(spark):

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv("data/movies_large.csv")
    )

    return df


def show_basic_information(df):

    print("\nDataset Schema")
    df.printSchema()

    print("\nTotal Rows")
    print(df.count())


def cache_dataframe(df):

    print("\nCaching DataFrame...")
    df.cache()


    df.count()

    print("DataFrame cached successfully.")


def average_movie_score(df):

    print("\nAverage Movie Score")

    df.select(
        avg("score").alias("Average Score")
    ).show()


def top_rated_movies(df):

    print("\nTop 10 Rated Movies")

    top_movies = (
        df.select("name", "genre", "score")
        .dropDuplicates(["name"])
        .orderBy(desc("score"))
        .limit(10)
    )

    top_movies.show(truncate=False)

    (
        top_movies
        .coalesce(1)
        .write
        .mode("overwrite")
        .option("header", True)
        .csv("output/top_movies")
    )

def movies_by_genre(df):

    print("\nMovies by Genre")

    genre_stats = (
        df.groupBy("genre")
        .agg(count("*").alias("Total Movies"))
        .orderBy(desc("Total Movies"))
    )

    genre_stats.show()

    genre_stats.coalesce(1).write.mode("overwrite").option(
        "header", True
    ).csv("output/genre_stats")


def movies_by_year(df):

    print("\nMovies by Year")

    yearly_stats = (
        df.groupBy("year")
        .agg(count("*").alias("Movies"))
        .orderBy("year")
    )

    yearly_stats.show()

    yearly_stats.coalesce(1).write.mode("overwrite").option(
        "header", True
    ).csv("output/yearly_stats")


def runtime_by_genre(df):

    print("\nAverage Runtime by Genre")

    runtime = (
        df.groupBy("genre")
        .agg(avg("runtime").alias("Average Runtime"))
        .orderBy(desc("Average Runtime"))
    )

    runtime.show()


def main():

    print("=" * 60)
    print("Movie Analytics Using PySpark")
    print("=" * 60)

    spark = create_spark_session()

    movies = load_dataset(spark)

    show_basic_information(movies)

    cache_dataframe(movies)

    average_movie_score(movies)

    top_rated_movies(movies)

    movies_by_genre(movies)

    movies_by_year(movies)

    runtime_by_genre(movies)

    spark.stop()

    print("\nAnalysis completed successfully!")


if __name__ == "__main__":
    main()