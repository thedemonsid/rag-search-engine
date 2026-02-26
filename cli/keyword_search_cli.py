#!/usr/bin/env python3

import argparse
import json
import os
import string
from nltk.stem import PorterStemmer

TRANS_TABLE = str.maketrans("", "", string.punctuation)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.abspath(os.path.join(BASE_DIR, "..", "data", "movies.json"))
stop_word_file_path = os.path.abspath(
    os.path.join(BASE_DIR, "..", "data", "stopwords.txt")
)

with open(stop_word_file_path, "r") as swf:
    content = swf.read()
    STOP_WORDS = set(content.splitlines())

stemmer = PorterStemmer()


def text_processor(input_string: str) -> list[str]:
    raw_tokens = input_string.strip().lower().translate(TRANS_TABLE).split()
    filtered_tokens = []
    for t in raw_tokens:
        if t not in STOP_WORDS:
            filtered_tokens.append(stemmer.stem(t))
    return filtered_tokens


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
            with open(file_path, "r") as file:
                data = json.load(file)
            processed_query = text_processor(query)
            for index, d in enumerate(data["movies"], 1):
                processed_title = text_processor(d["title"])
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
