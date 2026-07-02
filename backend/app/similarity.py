"""
Modul perhitungan kemiripan (similarity) untuk chatbot berbasis retrieval.

Memisahkan logika perhitungan similarity dari chatbot.py agar lebih
modular dan mudah diuji secara terpisah (unit test).
"""

from sklearn.metrics.pairwise import cosine_similarity


def compute_similarity(user_vector, tfidf_matrix):
    """
    Menghitung cosine similarity antara vektor pertanyaan user
    dengan seluruh matriks TF-IDF FAQ.

    Returns:
        numpy.ndarray: array skor similarity (0-1) untuk setiap FAQ.
    """
    return cosine_similarity(user_vector, tfidf_matrix)[0]


def get_best_match(similarities):
    """
    Mengambil index dan skor similarity tertinggi.

    Returns:
        tuple(int, float): (index_terbaik, skor_terbaik)
    """
    best_index = similarities.argmax()
    best_score = float(similarities[best_index])
    return best_index, best_score


def get_top_n(similarities, n=3):
    """
    Mengambil N index dengan similarity tertinggi, diurutkan dari
    yang paling mirip.

    Returns:
        numpy.ndarray: array index, terurut menurun berdasarkan skor.
    """
    return similarities.argsort()[-n:][::-1]


def confidence_level(score):
    """
    Mengklasifikasikan skor similarity menjadi level confidence
    yang mudah dibaca manusia.
    """
    if score >= 0.85:
        return "Sangat Tinggi"
    elif score >= 0.70:
        return "Tinggi"
    elif score >= 0.50:
        return "Sedang"
    else:
        return "Rendah"
