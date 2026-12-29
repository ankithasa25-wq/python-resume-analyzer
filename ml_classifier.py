
import pandas as pd
import re
import math
import pickle
from collections import Counter, defaultdict
from heapq import nlargest

# Load dataset
data = pd.read_csv("dataset/resume.csv")
data = data.dropna(subset=["Resume_str", "Category"])
data = data.drop_duplicates(subset=["Resume_str"])

# Text preprocessing
STOPWORDS = {
    "and", "the", "to", "of", "in", "for", "with", "a",
    "on", "is", "at", "as", "by", "an", "from", "or",
    "be", "was", "are", "this", "that", "it", "have",
    "has", "had", "will", "can", "i", "my", "we", "our",
    "state", "city", "company", "name", "all", "new",
    "skills", "experience", "work", "team", "manager"
}

def preprocess(text):
    text = str(text).lower()
    words = re.findall(r"[a-z]+", text)
    return [word for word in words
            if len(word) > 2 and word not in STOPWORDS]


# Calculate TF-IDF vectors
def build_vectors(documents):
    tokenized = [preprocess(doc) for doc in documents]
    total_docs = len(tokenized)

    document_frequency = Counter()

    for words in tokenized:
        document_frequency.update(set(words))

    idf = {
        word: math.log((total_docs + 1) / (frequency + 1)) + 1
        for word, frequency in document_frequency.items()
    }

    vectors = []

    for words in tokenized:
        counts = Counter(words)
        vector = {
            word: (1 + math.log(count)) * idf[word]
            for word, count in counts.items()
            if word in idf
        }

        norm = math.sqrt(sum(value ** 2 for value in vector.values()))

        if norm:
            vector = {
                word: value / norm
                for word, value in vector.items()
            }

        vectors.append(vector)

    return idf, vectors


# Calculate cosine similarity
def cosine_similarity(vector1, vector2):
    if len(vector1) > len(vector2):
        vector1, vector2 = vector2, vector1

    return sum(
        value * vector2.get(word, 0)
        for word, value in vector1.items()
    )


# Train final model
print("Training final resume classification model...")

documents = data["Resume_str"].tolist()
categories = data["Category"].tolist()

idf, vectors = build_vectors(documents)

model = {
    "idf": idf,
    "vectors": vectors,
    "categories": categories,
    "k": 7,
    "stopwords": STOPWORDS
}

# Save model
with open("resume_classifier.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nFINAL MODEL TRAINED SUCCESSFULLY")
print("--------------------------------")
print("Total resumes:", len(documents))
print("Career categories:", data["Category"].nunique())
print("Vocabulary size:", len(idf))
print("Algorithm: TF-IDF + Cosine Similarity")
print("K value: 7")
print("Saved model: resume_classifier.pkl")


# Predict career category for a new resume
def predict_resume(resume_text, model=None):
    if model is None:
        with open("resume_classifier.pkl", "rb") as file:
            model = pickle.load(file)

    words = preprocess(resume_text)
    counts = Counter(words)

    vector = {
        word: (1 + math.log(count)) * model["idf"][word]
        for word, count in counts.items()
        if word in model["idf"]
    }

    norm = math.sqrt(sum(value ** 2 for value in vector.values()))

    if norm == 0:
        return "Unable to classify resume"

    vector = {
        word: value / norm
        for word, value in vector.items()
    }

    category_scores = defaultdict(list)

    for saved_vector, category in zip(
        model["vectors"], model["categories"]
    ):
        similarity = cosine_similarity(vector, saved_vector)
        category_scores[category].append(similarity)

    final_scores = {}

    for category, similarities in category_scores.items():
        top_similarities = nlargest(model["k"], similarities)
        final_scores[category] = (
            sum(top_similarities) / len(top_similarities)
        )

    return max(final_scores, key=final_scores.get)
