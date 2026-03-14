from cli.schemas.movies import Movie, MoviesData
import json
import constants


class InvertedIndex:
    index: dict[str, list[int]] = {}
    docmap: dict[int, Movie] = {}

    def __init__(self) -> None:
        pass

    def __add_document(self, doc_id, text):
        pass

    def build(self):
        with open(constants.data_file_path, "r") as file:
            data: MoviesData = json.load(file)
        for i, d in enumerate(data["movies"], 1):
            self.docmap[i] = d
