import sqlite3
import re

DB_NAME = "math_rag.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS knowledge_base (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        topic TEXT,
        difficulty TEXT
        
    )
    """)

    conn.commit()
    conn.close()

def insert_knowledge(question, answer, topic, difficulty):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO knowledge_base (question, answer, topic, difficulty)
    VALUES (?, ?, ?, ?)
    """, (question, answer, topic, difficulty))

    conn.commit()
    conn.close()

def get_all_knowledge():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, question, answer, topic, difficulty
    FROM knowledge_base
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows

def extract_search_terms(text):
    words = re.findall(r"\b[a-zA-ZÀ-ÿ]+\b", text.lower())

    stopwords = {
        "le", "la", "les", "un", "une", "des", "de", "du", "et",
        "à", "a", "je", "tu", "il", "elle", "nous", "vous", "ils",
        "elles", "ce", "cette", "ça", "est", "suis", "es", "sont",
        "mon", "ma", "mes", "ton", "ta", "tes", "dans", "en", "pour",
        "que", "qui", "quoi", "sur", "avec", "pas", "plus", "comme",
        "faire", "comment", "explique", "moi"
    }

    return [word for word in words if word not in stopwords and len(word) > 2]

def search_knowledge(user_query):
    terms = extract_search_terms(user_query)

    if not terms:
        return []

    conn = get_connection()
    cursor = conn.cursor()

    conditions = []
    params = []

    for term in terms:
        conditions.append("(question LIKE ? OR answer LIKE ? OR topic LIKE ?)")
        like_term = f"%{term}%"
        params.extend([like_term, like_term, like_term])

    sql = f"""
    SELECT question, answer, topic, difficulty
    FROM knowledge_base
    WHERE {" OR ".join(conditions)}
    LIMIT 5
    """

    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    return rows