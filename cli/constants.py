import string
import os

TRANS_TABLE = str.maketrans("", "", string.punctuation)
DATA_DIR = os.path.dirname(os.path.abspath(__file__))

data_file_path = os.path.abspath(os.path.join(DATA_DIR, "..", "data", "movies.json"))
stop_word_file_path = os.path.abspath(
    os.path.join(DATA_DIR, "..", "data", "stopwords.txt")
)
