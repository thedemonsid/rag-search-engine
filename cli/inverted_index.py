from collections import Counter
from copy import Error

from cli import text_processor
import json
from cli import constants
import pickle
from pathlib import Path
from utils.singleton import SingletonMeta
from cli.schemas.movies import Movie, MoviesData


class InvertedIndex(metaclass=SingletonMeta):
    index: dict[str, set[int]] = {}
    docmap: dict[int, Movie] = {}
    term_frequencies: dict[int, Counter[str]] = {}

    def __init__(self) -> None:
        pass

    def get_movies_count(self):
        return self.docmap.__len__()

    def __add_document(self, doc_id: int, text: str):
        if text not in self.index:
            self.index[text] = set()

        self.index[text].add(doc_id)

    def build(self):
        with open(constants.data_file_path, "r") as file:
            data: MoviesData = json.load(file)
        for i, d in enumerate(data["movies"], 1):
            self.docmap[i] = d
            tokens = text_processor.process_input_and_return_tokens(
                f"{self.docmap[i]['title']} {self.docmap[i]['description']}"
            )
            tf_for_doc = Counter(tokens)
            self.term_frequencies[i] = tf_for_doc
            for token in tokens:
                self.__add_document(i, token)
        self.save()

    def get_documents(self, term) -> list[int]:
        if term not in self.index:
            return []
        documents = list(self.index[term])
        documents.sort()
        return documents

    def get_tf(self, doc_id, term):
        tokens = text_processor.process_input_and_return_tokens(term)
        if tokens.__len__() > 1:
            raise Error("Backchodi na kar be")

        if not tokens:
            return 0
        print(self.term_frequencies[doc_id].most_common(5))
        print("Movie Name: ", self.docmap[doc_id]["title"])
        return self.term_frequencies[doc_id][tokens[0]]

    def save(self):
        Path("data/cache").mkdir(parents=True, exist_ok=True)
        pickle.dump(self.index, open("data/cache/index.pkl", "wb"))
        pickle.dump(self.docmap, open("data/cache/docmap.pkl", "wb"))
        pickle.dump(self.term_frequencies, open("data/cache/tf.pkl", "wb"))

    def load(self):
        if not self.index:
            print("Loaded the index")
            self.index = pickle.load(open("data/cache/index.pkl", "rb"))
        if not self.docmap:
            print("Loaded the docmap")
            self.docmap = pickle.load(open("data/cache/docmap.pkl", "rb"))

        if not self.term_frequencies:
            print("Loaded the term_frequencies")
            self.term_frequencies = pickle.load(open("data/cache/tf.pkl", "rb"))
