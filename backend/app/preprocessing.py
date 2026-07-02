import re
import string
import nltk

from nltk.corpus import stopwords

try:
    stop_words = set(stopwords.words("indonesian"))
except:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("indonesian"))


def preprocess(text):

    if not isinstance(text, str):
        return ""

    # lowercase
    text = text.lower()

    # hapus url
    text = re.sub(r"http\S+", "", text)

    # hapus angka
    text = re.sub(r"\d+", "", text)

    # hapus tanda baca
    text = text.translate(str.maketrans("", "", string.punctuation))

    # hapus spasi berlebih
    text = re.sub(r"\s+", " ", text).strip()

    # tokenisasi
    words = text.split()

    # stopword removal
    words = [w for w in words if w not in stop_words]

    return " ".join(words)