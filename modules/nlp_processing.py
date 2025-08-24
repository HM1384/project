# module/nlp_processing.py
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

def summarize_text(text, max_sentences=5):
    sentences = text.split(".")
    return ". ".join(sentences[:max_sentences])

def extract_keywords(text, top_n=10):
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform([text])
    indices = X.toarray().argsort()[0][::-1]
    features = vectorizer.get_feature_names_out()
    return [features[i] for i in indices[:top_n]]
