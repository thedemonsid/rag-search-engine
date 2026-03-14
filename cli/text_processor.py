from nltk.stem import PorterStemmer
from cli import constants


with open(constants.stop_word_file_path, "r") as swf:
    content = swf.read()
    STOP_WORDS = set(content.splitlines())

stemmer = PorterStemmer()


def process_input_and_return_tokens(input_string: str) -> list[str]:
    raw_tokens = input_string.strip().lower().translate(constants.TRANS_TABLE).split()
    filtered_tokens = []
    for t in raw_tokens:
        if t not in STOP_WORDS:
            filtered_tokens.append(stemmer.stem(t))
    return filtered_tokens
