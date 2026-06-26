import pandas as pd
import math


def load_data(file_path):

    return pd.read_csv(file_path)


def create_large_dataset(df, target_rows=1000000):
  

    current_rows = len(df)

    repeat_count = math.ceil(target_rows / current_rows)

    print(f"Current rows : {current_rows}")
    print(f"Repeating dataset {repeat_count} times...")

    large_df = pd.concat([df] * repeat_count, ignore_index=True)

    large_df = large_df.iloc[:target_rows]

    return large_df


def save_data(df, output_file):
    df.to_csv(output_file, index=False)
    print(f"\nLarge dataset saved to {output_file}")


def main():

    print("=" * 50)
    print("Creating Large Dataset")
    print("=" * 50)

    input_file = "data/movies_cleaned.csv"
    output_file = "data/movies_large.csv"

    movies = load_data(input_file)

    large_movies = create_large_dataset(movies)

    print(f"\nFinal rows : {len(large_movies)}")

    save_data(large_movies, output_file)

    print("\nLarge dataset created successfully!")


if __name__ == "__main__":
    main()