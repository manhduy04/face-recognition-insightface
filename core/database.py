import faiss
import numpy as np
import json
import os

INDEX_PATH = "database/faiss.index"
META_PATH = "database/metadata.json"

DIMENSION = 512


def load_index():
    if os.path.exists(INDEX_PATH):
        return faiss.read_index(INDEX_PATH)

    return faiss.IndexFlatIP(DIMENSION)


def save_index(index):
    faiss.write_index(index, INDEX_PATH)


def load_metadata():
    if os.path.exists(META_PATH):
        with open(META_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    return {}


def save_metadata(data):
    with open(META_PATH, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=4
        )