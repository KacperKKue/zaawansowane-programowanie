
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Movie, Link, Rating, Tag


app = FastAPI()


@app.get("/")
def hello():
    return {"hello": "world"}


@app.get("/movies")
def get_movies(db: Session = Depends(get_db)):
    movies = db.query(Movie).all()

    return [
        {
            "id": movie.id,
            "title": movie.title,
            "genres": movie.genres
        }
        for movie in movies
    ]


@app.get("/links")
def get_links(db: Session = Depends(get_db)):
    links = db.query(Link).all()

    return [
        {
            "movieId": link.id,
            "imdbId": link.imdbId,
            "tmdbId": link.tmdbId
        }
        for link in links
    ]


@app.get("/ratings")
def get_ratings(db: Session = Depends(get_db)):
    ratings = db.query(Rating).all()

    return [
        {
            "userId": rating.userId,
            "movieId": rating.movieId,
            "rating": rating.rating,
            "timestamp": rating.timestamp
        }
        for rating in ratings
    ]


@app.get("/tags")
def get_tags(db: Session = Depends(get_db)):
    tags = db.query(Tag).all()

    return [
        {
            "userId": tag.userId,
            "movieId": tag.movieId,
            "tag": tag.tag,
            "timestamp": tag.timestamp
        }
        for tag in tags
    ]
