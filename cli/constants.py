import string
import os

TRANS_TABLE = str.maketrans("", "", string.punctuation)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.abspath(os.path.join(BASE_DIR, "..", "data", "movies.json"))
stop_word_file_path = os.path.abspath(
    os.path.join(BASE_DIR, "..", "data", "stopwords.txt")
)
