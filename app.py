
import streamlit as st
from pypdf import PdfReader
from collections import Counter
import re
import math

st.set_page_config(
    page_title="Banking Knowledge Platform",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Intelligent Banking Knowledge & Advisory Platform")
st.caption("AI-assisted personal demo project")

documents = [
    "Sample loan policy: Applicants must provide income proof and identity documents.",
    "Sample KYC policy: Know Your Customer requires identity and address verification.",
    "AML refers to Anti-Money Laundering procedures.",
    "Sample credit card policy: Eligibility depends on income and credit history.",
    "A savings account allows customers to deposit and withdraw money."
]

def similarity(a, b):
    a = Counter(re.findall(r"\w+", a.lower()))
    b = Counter(re.findall(r"\w+", b.lower()))

    dot = sum(a[word] * b[word] for word in a)

    norm_a = math.sqrt(sum(v*v for v in a.values()))
    norm_b = math.sqrt(sum(v*v for v in b.values()))

    if norm_a == 0 or norm_b == 0:
        return 0

    return dot / (norm_a * norm_b)

uploaded_file = st.file_uploader(
    "Upload Banking Policy PDF",
    type=["pdf"]
)

if uploaded_file is not None:
    try:
        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            words = (page.extract_text() or "").split()

            for i in range(0, len(words), 150):
                documents.append(
                    " ".join(words[i:i+150])
                )

        st.success("PDF processed successfully!")
    except Exception:
        st.error("Unable to read PDF.")

question = st.text_input("Ask your banking question")

if st.button("Get Answer"):
    if question.strip():
        scores = [
            similarity(question, doc)
            for doc in documents
        ]

        index = scores.index(max(scores))

        if scores[index] > 0.1:
            st.subheader("Retrieved Answer")
            st.write(documents[index])
            st.caption(f"Source passage: {index + 1}")
            st.write(f"Similarity Score: {scores[index]:.2f}")
        else:
            st.warning("No relevant information found.")
    else:
        st.warning("Please enter a question.")

st.sidebar.header("Project Technologies")
st.sidebar.write("Python")
st.sidebar.write("Streamlit")
st.sidebar.write("NLP")
st.sidebar.write("Cosine Similarity")
st.sidebar.write("PDF Processing")