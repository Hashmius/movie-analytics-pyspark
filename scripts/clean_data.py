import pandas as pd
import csv


def load_data(file_path):
    

    with open(file_path, "r", encoding="latin-1") as file:
        sample = file.read(5000)
        delimiter = csv.Sniffer().sniff(sample).delimiter

    print(f"Detected delimiter: '{delimiter}'")

    df = pd.read_csv(
        file_path,
        encoding="latin-1",
        sep=delimiter
    )

    return df


def show_basic_info(df):
    print("\nFirst 5 Rows")
    print(df.head())

    print("\nDataset Shape")
    print(df.shape)

    print("\nColumn Names")
    print(df.columns.tolist())

    print("\nMissing Values")
    print(df.isnull().sum())


def clean_data(df):

    print("\nRemoving duplicate rows...")
    df = df.drop_duplicates()

    text_columns = [
        "rating",
        "genre",
        "director",
        "writer",
        "star",
        "country",
        "company"
    ]

    for column in text_columns:
        df[column] = df[column].fillna("Unknown")
        df[column] = df[column].str.strip()

    number_columns = [
        "score",
        "votes",
        "budget",
        "gross",
        "runtime"
    ]

    for column in number_columns:
        df[column] = df[column].fillna(df[column].median())

    df = df.dropna(subset=["name"])

    return df


def save_data(df):

    output_file = "data/movies_cleaned.csv"

    df.to_csv(output_file, index=False)

    print(f"\nCleaned dataset saved to {output_file}")


def main():

    print("=" * 50)
    print("Movie Dataset Cleaning")
    print("=" * 50)

    file_path = "data/movies.csv"

    movies = load_data(file_path)

    show_basic_info(movies)

    movies = clean_data(movies)

    print("\nFinal Dataset Shape")
    print(movies.shape)

    save_data(movies)

    print("\nCleaning completed successfully!")


if __name__ == "__main__":
    main()