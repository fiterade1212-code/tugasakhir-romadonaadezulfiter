import os
import time
import sqlite3
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from app.preprocessing import preprocess
from app.similarity import compute_similarity, get_best_match, get_top_n, confidence_level

# ==========================
# Database
# ==========================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "campus.db")

vectorizer = TfidfVectorizer(ngram_range=(1, 2))


# ==========================
# Load FAQ
# ==========================
def load_faq():

    conn = sqlite3.connect(DB_PATH)

    faq = pd.read_sql_query("SELECT * FROM faq", conn)

    conn.close()

    if faq.empty:
        return None, None

    faq["processed"] = faq["question"].apply(preprocess)

    tfidf_matrix = vectorizer.fit_transform(faq["processed"])

    return faq, tfidf_matrix


faq, tfidf_matrix = load_faq()


# ==========================
# Chatbot
# ==========================
def get_answer(user_question):

    global faq
    global tfidf_matrix

    # Reload jika FAQ kosong
    if faq is None:
        faq, tfidf_matrix = load_faq()

    if faq is None:
        return {
            "category": "-",
            "answer": "Database FAQ masih kosong.",
            "confidence": 0,
            "confidence_level": "-",
            "response_time_ms": 0,
            "top_matches": []
        }

    start = time.time()

    processed = preprocess(user_question)

    user_vector = vectorizer.transform([processed])

    similarities = compute_similarity(user_vector, tfidf_matrix)

    best_index, best_score = get_best_match(similarities)

    # ==========================
    # Confidence Level
    # ==========================
    level = confidence_level(best_score)

    # ==========================
    # Top 3
    # ==========================
    top3 = get_top_n(similarities, n=3)

    top_matches = []

    for idx in top3:

        top_matches.append({

            "category": faq.iloc[idx]["category"],

            "question": faq.iloc[idx]["question"],

            "score": round(float(similarities[idx]) * 100, 2)

        })

    response_time = round((time.time() - start) * 1000, 2)

    # ==========================
    # Simpan History
    # ==========================
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    if best_score < 0.40:

        answer = "Maaf, saya belum menemukan jawaban."

        category = "-"

    else:

        answer = faq.iloc[best_index]["answer"]

        category = faq.iloc[best_index]["category"]

    cursor.execute("""
        INSERT INTO history(question,answer,confidence)
        VALUES(?,?,?)
    """, (
        user_question,
        answer,
        round(best_score * 100, 2)
    ))

    conn.commit()

    conn.close()

    # ==========================
    # Response
    # ==========================
    return {

        "category": category,

        "answer": answer,

        "confidence": round(best_score * 100, 2),

        "confidence_level": level,

        "response_time_ms": response_time,

        "top_matches": top_matches

    }