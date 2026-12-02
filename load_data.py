
import csv

from database import engine, SessionLocal, Base
from models import Movie, Link, Rating, Tag


Base.metadata.create_all(bind=engine)


db = SessionLocal()

try:
    db.query(Tag).delete()
    db.query(Rating).delete()
    db.query(Link).delete()
    db.query(Movie).delete()

    # IMPORT MOVIES
    with open("data/movies.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            movie = Movie(
                id=int(row["movieId"]),
                title=row["title"],
                genres=row["genres"]
            )
            db.add(movie)

    db.flush()

    with open("data/links.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            link = Link(
                id=int(row["movieId"]),
                imdbId=row["imdbId"],
                tmdbId=row["tmdbId"] or None
            )
            db.add(link)

    with open("data/ratings.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rating = Rating(
                userId=int(row["userId"]),
                movieId=int(row["movieId"]),
                rating=float(row["rating"]),
                timestamp=int(row["timestamp"])
            )
            db.add(rating)

    with open("data/tags.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            tag = Tag(
                userId=int(row["userId"]),
                movieId=int(row["movieId"]),
                tag=row["tag"],
                timestamp=int(row["timestamp"])
            )
            db.add(tag)

    db.commit()

    print("Dane zostały zaimportowane!")

except Exception:
    db.rollback()
    raise

finally:
    db.close()
