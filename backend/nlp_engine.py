import re
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from keybert import KeyBERT
import textstat


try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
    kw_model = KeyBERT(model=model)
except Exception as e:
    print(f"Error loading the models: {e}")

# Convert text to embedding vectors
def get_embedding(text: str):
    if not text: 
        return []
    return model.encode(text)

# Cosine similarity 
def calculate_similarity(vec1, vec2) -> float:
    v1 = np.array(vec1).reshape(1, -1)
    v2 = np.array(vec2).reshape(1, -1)
    return float(cosine_similarity(v1, v2)[0][0])

# Extract keywords
def extract_keywords(text: str, n: int = 5) -> list:
    if not text: 
        return []
    keywords = kw_model.extract_keywords(text, keyphrase_ngram_range=(1, 2), use_mmr= True, diversity=0.7, stop_words='english', top_n=n)
    return [kw[0] for kw in keywords]

# Basic reading metrics
def get_text_stats(text: str) -> dict:

    words = len(text.split())
    reading_time = max(1, round(words / 200)) 
    readability = textstat.flesch_reading_ease(text)
    
    return {
        "word_count": words, 
        "reading_time_mins": reading_time, 
        "readability_score": readability
    }


def get_keyword_metrics(text: str, keyword: str) -> dict:
    text_lower = text.lower()
    kw_lower = keyword.lower()
    
    # regex to find exact word boundaries
    count = len(re.findall(r'\b' + re.escape(kw_lower) + r'\b', text_lower))
    words = len(text.split())
    
    density = round((count / words) * 100, 2) if words > 0 else 0.0
    
    # Check if keyword is in the first 100 words
    first_100 = " ".join(text_lower.split()[:100])
    in_intro = kw_lower in first_100
    
    return {
        "keyword_count": count, 
        "keyword_density": density, 
        "in_intro": in_intro
    }