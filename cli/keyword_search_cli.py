#!/usr/bin/env python3

import argparse
from cli.inverted_index import InvertedIndex
from .text_processor import process_input_and_return_tokens


def search_cli() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    subparsers.add_parser("build", help="Create the inverted index")

    args = parser.parse_args()
    inverted_index = InvertedIndex()
    match args.command:
        case "search":
            query = args.query
            query_tokens = process_input_and_return_tokens(query)
            print("Searching for: ", args.query)
            inverted_index.load()
            matched_movies = []
            for token in query_tokens:
                matched_movies.extend(inverted_index.get_documents(token))
            for movie_id in matched_movies:
                movie = inverted_index.docmap[movie_id]
                print(f"{movie['id']}. {movie['title']}")
            pass
        case "build":
            inverted_index.build()
            pass
        case _:
            parser.print_help()
