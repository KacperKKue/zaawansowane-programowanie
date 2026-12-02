
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column("movieId", Integer, primary_key=True)
    title = Column(String)
    genres = Column(String)


class Link(Base):
    __tablename__ = "links"

    id = Column("movieId", Integer, ForeignKey("movies.movieId"), primary_key=True)
    imdbId = Column(String)
    tmdbId = Column(String, nullable=True)


class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    userId = Column(Integer)
    movieId = Column(Integer, ForeignKey("movies.movieId"))
    rating = Column(Float)
    timestamp = Column(Integer)


class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, autoincrement=True)
    userId = Column(Integer)
    movieId = Column(Integer, ForeignKey("movies.movieId"))
    tag = Column(String)
    timestamp = Column(Integer)
