"""
CSE 310 Module 1 - Data Analysis Project
Dataset: Netflix Movies and TV Shows
Student: Aruzhan Abilmazhin
"""

import pandas as pd
import matplotlib.pyplot as plt


DATA_PATH = "data/netflix_titles.csv"


def load_dataset(file_path):
    """Load the Netflix CSV dataset."""
    data = pd.read_csv(file_path)
    return data


def show_dataset_overview(data):
    """Display basic information about the dataset."""
    print("DATASET OVERVIEW")
    print("=" * 50)
    print("Rows and columns:", data.shape)
    print("\nColumns:")
    print(data.columns.tolist())
    print("\nFirst five rows:")
    print(data.head())


def clean_dataset(data):
    """Clean missing values and convert data types."""
    cleaned_data = data.copy()

    cleaned_data["country"] = cleaned_data["country"].fillna("Unknown")
    cleaned_data["rating"] = cleaned_data["rating"].fillna("Unknown")
    cleaned_data["director"] = cleaned_data["director"].fillna("Unknown")
    cleaned_data["cast"] = cleaned_data["cast"].fillna("Unknown")

    cleaned_data["release_year"] = pd.to_numeric(
        cleaned_data["release_year"],
        errors="coerce"
    )

    cleaned_data = cleaned_data.dropna(subset=["release_year"])
    cleaned_data["release_year"] = cleaned_data["release_year"].astype(int)

    return cleaned_data


def analyze_movie_tv_ratio(data):
    """Answer question 1: compare Movies and TV Shows."""
    print("\nQUESTION 1")
    print("=" * 50)
    print("What is the ratio of Movies to TV Shows on Netflix?")

    type_counts = data["type"].value_counts()
    type_percentages = data["type"].value_counts(normalize=True) * 100

    print("\nCounts:")
    print(type_counts)

    print("\nPercentages:")
    print(type_percentages.round(2))

    print("\nAnswer:")
    print(
        "Netflix has more Movies than TV Shows. "
        "In this dataset, Movies make up the majority of the content."
    )

    return type_counts


def analyze_top_countries(data):
    """Answer question 2: find countries with the most Netflix content."""
    print("\nQUESTION 2")
    print("=" * 50)
    print("Which countries produce the most Netflix content?")

    country_data = data[data["country"] != "Unknown"].copy()
    country_data["country"] = country_data["country"].str.split(", ")

    exploded_countries = country_data.explode("country")

    top_countries = (
        exploded_countries["country"]
        .value_counts()
        .head(10)
    )

    print("\nTop 10 countries:")
    print(top_countries)

    print("\nAnswer:")
    print(
        "The United States produced the most Netflix content, "
        "followed by India and the United Kingdom."
    )

    return top_countries


def analyze_releases_by_year(data):
    """Answer question 3: count Netflix releases by year."""
    print("\nQUESTION 3")
    print("=" * 50)
    print("How has the number of Netflix releases changed over time?")

    filtered_data = data[data["release_year"] >= 2000]

    releases_by_year = (
        filtered_data
        .groupby("release_year")
        .size()
        .sort_index()
    )

    print("\nReleases by year from 2000:")
    print(releases_by_year)

    print("\nAnswer:")
    print(
        "The number of Netflix titles increased strongly after 2000. "
        "The largest growth appears in the years after 2015."
    )

    return releases_by_year


def analyze_top_ratings(data):
    """Extra analysis: find the most common content ratings."""
    print("\nEXTRA ANALYSIS")
    print("=" * 50)
    print("What are the most common Netflix ratings?")

    rating_counts = (
        data["rating"]
        .value_counts()
        .head(10)
    )

    print("\nTop 10 ratings:")
    print(rating_counts)

    return rating_counts


def create_release_year_graph(releases_by_year):
    """Create and save a line graph for releases by year."""
    plt.figure(figsize=(10, 6))

    plt.plot(
        releases_by_year.index,
        releases_by_year.values,
        marker="o"
    )

    plt.title("Netflix Titles Released by Year")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("netflix_releases_by_year.png")
    plt.show()


def create_country_graph(top_countries):
    """Create and save a bar graph for the top countries."""
    plt.figure(figsize=(10, 6))

    top_countries.plot(kind="bar")

    plt.title("Top 10 Countries Producing Netflix Content")
    plt.xlabel("Country")
    plt.ylabel("Number of Titles")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("top_countries.png")
    plt.show()


def create_type_graph(type_counts):
    """Create and save a bar graph for Movies and TV Shows."""
    plt.figure(figsize=(7, 5))

    type_counts.plot(kind="bar")

    plt.title("Movies vs TV Shows on Netflix")
    plt.xlabel("Content Type")
    plt.ylabel("Number of Titles")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig("movies_vs_tvshows.png")
    plt.show()


def main():
    """Run the complete data analysis program."""
    netflix_data = load_dataset(DATA_PATH)

    show_dataset_overview(netflix_data)

    cleaned_data = clean_dataset(netflix_data)

    type_counts = analyze_movie_tv_ratio(cleaned_data)

    top_countries = analyze_top_countries(cleaned_data)

    releases_by_year = analyze_releases_by_year(cleaned_data)

    analyze_top_ratings(cleaned_data)

    create_type_graph(type_counts)

    create_country_graph(top_countries)

    create_release_year_graph(releases_by_year)

    print("\nPROJECT COMPLETE")
    print("=" * 50)
    print("The analysis is complete.")
    print("Graphs were saved as:")
    print("- movies_vs_tvshows.png")
    print("- top_countries.png")
    print("- netflix_releases_by_year.png")


if __name__ == "__main__":
    main()