from io import BytesIO
from typing import List
import pandas as pd


def save_text_as_txt(text: str) -> BytesIO:
    """Save a single text string as a TXT file in memory."""
    bio = BytesIO()
    bio.write(text.encode("utf-8"))
    bio.seek(0)
    return bio


def save_texts_as_csv(texts: List[str]) -> BytesIO:
    """Save a list of texts (pages) as a CSV file in memory."""
    df = pd.DataFrame({"page": range(1, len(texts) + 1), "text": texts})
    bio = BytesIO()
    df.write_csv(bio, index=False, encoding="utf-8")  # <-- WRONG (if user used this)
    bio.seek(0)
    return bio
