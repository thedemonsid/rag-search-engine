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

    def __init__(self) -> None:
        pass

    def __add_document(self, doc_id, text):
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
            for token in tokens:
                self.__add_document(i, token)

    def get_documents(self, term) -> list[int]:
        documents = list(self.index[term])
        documents.sort()
        return documents

    def save(self):
        Path("data/cache").mkdir(parents=True, exist_ok=True)
        pickle.dump(self.index, open("data/cache/index.pkl", "wb"))
        pickle.dump(self.docmap, open("data/cache/docmap.pkl", "wb"))
