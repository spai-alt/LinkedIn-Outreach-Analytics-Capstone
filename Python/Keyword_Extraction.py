"""Count words in fictional replies; not a sentiment model."""
import re
from collections import Counter
from pathlib import Path
from Data_Cleaning import clean_data

if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "Data" / "Synthetic_Prospect_Data.csv"
    stop = {"in", "a", "the", "for", "please"}
    words = Counter(word for row in clean_data(path)
                    for word in re.findall(r"[a-z]+", row["message"].lower())
                    if word not in stop)
    print(words.most_common(10))
