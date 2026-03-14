#!/usr/bin/env python3

import argparse
import json
import constants
from cli.schemas.movies import MoviesData
import text_processor


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()
    match args.command:
        case "search":
            query = args.query
            print("Searching for: ", args.query)
            with open(constants.data_file_path, "r") as file:
                data: MoviesData = json.load(file)
            processed_query = text_processor.process_input_and_return_tokens(query)
            for index, d in enumerate(data["movies"], 1):
                processed_title = text_processor.process_input_and_return_tokens(
                    d["title"]
                )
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
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
