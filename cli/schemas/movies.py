from typing import TypedDict


class Movie(TypedDict):
    id: int
    title: str
    description: str


class MoviesData(TypedDict):
    movies: list[Movie]
