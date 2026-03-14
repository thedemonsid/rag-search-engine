#!/usr/bin/env python3

import argparse
import json
from cli.inverted_index import InvertedIndex
from cli import constants
from .schemas.movies import MoviesData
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
            print("Searching for: ", args.query)
            with open(constants.data_file_path, "r") as file:
                data: MoviesData = json.load(file)
            processed_query = process_input_and_return_tokens(query)
            for index, d in enumerate(data["movies"], 1):
                processed_title = process_input_and_return_tokens(d["title"])
                match_found = False
                for q_token in processed_query:
                    for token in processed_title:
                        if q_token == token:
                            match_found = True
                            break
                    if match_found:
                        break
                if match_found:
                    print(f"{index}. {d['title']}")
                    print(f"\t Processed Title : {processed_title}")
                    print(f"\t Processed Query : {processed_query}")

            pass
        case "build":
            inverted_index.build()
            print(
                f"First document for token 'merida' = {inverted_index.get_documents('merida')[0]}"
            )
            pass
        case _:
            parser.print_help()
