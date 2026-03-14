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

    tf_parser = subparsers.add_parser(
        "tf", help="Find the term frequency in a document"
    )
    tf_parser.add_argument("document_id", type=int, help="document id ")
    tf_parser.add_argument("term", type=str, help="term to search in the document_id")

    args = parser.parse_args()
    inverted_index = InvertedIndex()
    inverted_index.load()
    match args.command:
        case "search":
            query = args.query
            query_tokens = process_input_and_return_tokens(query)
            print("Searching for: ", args.query)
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
        case "tf":
            document_id = args.document_id
            term = args.term
            print(
                f"Term frequency for the term {term} in document_id {document_id} is {inverted_index.get_tf(document_id, term)}"
            )
            pass
        case _:
            parser.print_help()
