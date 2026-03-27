#!/usr/bin/env python3

import argparse
import math
from cli.inverted_index import InvertedIndex
from .text_processor import process_input_and_return_tokens
from cli import text_processor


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

    idf_parser = subparsers.add_parser(
        "idf", help="Find the Inverse Documnet Frequency for the term"
    )
    idf_parser.add_argument(
        "idf_term", type=str, help="A word for which we want to find the idf"
    )
    tfidf_parser = subparsers.add_parser(
        "tfidf", help="Find tf-idf for given string and document"
    )
    tfidf_parser.add_argument("document_id", type=int, help="document id ")
    tfidf_parser.add_argument(
        "term", type=str, help="term to search in the document_id"
    )

    args = parser.parse_args()
    inverted_index = InvertedIndex()
    inverted_index.load()
    match args.command:
        case "search":
            query = args.query
            query_tokens = process_input_and_return_tokens(query)
            print("Query Tokens", query_tokens)
            print("Searching for: ", args.query)
            matched_movies = []
            for token in query_tokens:
                matched_movies.extend(inverted_index.get_documents(token))
            print("Results :- ")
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
        case "idf":
            tokens = text_processor.process_input_and_return_tokens(args.idf_term)

            term = tokens[0] if tokens else "the"

            total_doc_count = inverted_index.get_movies_count()

            doc_ids = inverted_index.index.get(term, [])
            term_match_doc_count = len(doc_ids)

            idf = math.log((total_doc_count + 1) / (term_match_doc_count + 1))

            print(f"{term_match_doc_count} / {total_doc_count}")
            print(f"Inverse document frequency of '{term}': {idf.__round__(2)}")
            pass

        case "tfidf":
            document_id = args.document_id
            term = args.term

            tokens = text_processor.process_input_and_return_tokens(term)

            term = tokens[0] if tokens else "the"

            total_doc_count = inverted_index.get_movies_count()

            doc_ids = inverted_index.index.get(term, [])
            term_match_doc_count = len(doc_ids)

            idf = math.log((total_doc_count + 1) / (term_match_doc_count + 1))
            tf = inverted_index.get_tf(document_id, term)
            tf_idf = tf * idf
            print("tf = ", tf)
            print("idf = ", idf.__round__(2))
            print(
                f"TF-IDF for document_id {document_id} and term {term} is {tf_idf.__round__(2)}"
            )
            pass
        case _:
            parser.print_help()
