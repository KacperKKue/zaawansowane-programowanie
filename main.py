from fastapi import FastAPI
import csv

from Links import Links
from Movie import Movie
from Rating import Rating
from Tag import Tag

app = FastAPI()


@app.get("/links")
def links_endpoint():
    return get_links()


@app.get("/ratings")
def ratings_endpoint():
    return get_ratings()


@app.get("/tags")
def tags_endpoint():
    return get_tags()


@app.get("/movies")
def movies_endpoint():
    return get_movies()


def get_movies():
    movies = []

    with open("data/movies.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            movie = Movie(
                row["movieId"],
                row["title"],
                row["genres"]
            )

            movies.append(movie.__dict__)

    return movies


def get_links():
    links = []

    with open("data/links.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            link = Links(
                row["movieId"],
                row["imdbId"],
                row["tmdbId"]
            )

            links.append(link.__dict__)

    return links


def get_ratings():
    ratings = []

    with open("data/ratings.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rating = Rating(
                row["userId"],
                row["movieId"],
                row["rating"],
                row["timestamp"]
            )

            ratings.append(rating.__dict__)

    return ratings


def get_tags():
    tags = []

    with open("data/tags.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            tag = Tag(
                row["userId"],
                row["movieId"],
                row["tag"],
                row["timestamp"]
            )

            tags.append(tag.__dict__)

    return tags