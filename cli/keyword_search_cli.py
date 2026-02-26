#!/usr/bin/env python3

import argparse
import json
import os


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "../data/movies.json")

    match args.command:
        case "search":
            query = args.query
            print("Searching for: ", args.query)
            with open(file_path, "r") as file:
                data = json.load(file)
            index = 1
            for d in data["movies"]:
                if d["title"].find(query) != -1:
                    print(str(index) + ".", "Movie ", d["title"])
                    index = index + 1
            pass
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
