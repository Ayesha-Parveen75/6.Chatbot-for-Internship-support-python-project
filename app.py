import csv
import re
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).parent
FAQ_FILE = BASE_DIR / "faq_dataset.csv"
TICKETS_FILE = BASE_DIR / "support_tickets.csv"

def load_knowledge():
    items = []
    for filename in (FAQ_FILE, TICKETS_FILE):
        if not filename.exists():
            continue
        with filename.open("r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                question = (row.get("question") or "").strip()
                answer = (row.get("answer") or row.get("resolution") or "").strip()
                category = (row.get("category") or "General").strip()
                if question and answer:
                    items.append({"question": question, "answer": answer, "category": category})
    return items

def tokenize(text):
    # Lightweight local matching; no external model/API needed.
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def similarity(query, candidate):
    q, c = tokenize(query), tokenize(candidate)
    if not q or not c:
        return 0.0
    overlap = len(q & c)
    # Dice score with small bonus for exact phrase / shared key terms.
    score = (2 * overlap) / (len(q) + len(c))
    if query.lower().strip() in candidate.lower():
        score += 0.25
    return min(score, 1.0)

def find_answer(query, knowledge, threshold=0.10):
    ranked = sorted(
        ((similarity(query, item["question"] + " " + item["category"]), item)
         for item in knowledge),
        key=lambda x: x[0],
        reverse=True
    )
    if ranked and ranked[0][0] >= threshold:
        return ranked[0][1], ranked[0][0]
    return None, (ranked[0][0] if ranked else 0.0)

st.set_page_config(page_title="Internship Support Chatbot", page_icon="💬", layout="centered")
st.title("💬 Chatbot for Internship Support")
st.caption("Demo chatbot using a local FAQ and sample support-ticket dataset. No external API required.")

knowledge = load_knowledge()
if not knowledge:
    st.error("Knowledge files are missing or empty. Ensure faq_dataset.csv and support_tickets.csv are beside app.py.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I can help with common internship questions such as onboarding, task submission, attendance, mentors, certificates, and technical setup. What would you like to know?"}
    ]

with st.sidebar:
    st.header("About this demo")
    st.write(f"Loaded knowledge entries: **{len(knowledge)}**")
    st.write("This prototype retrieves the closest sample question using word overlap. It is not a GPT/Rasa/Hugging Face model.")
    st.warning("Sample data is fictional. Confirm important policies with your internship coordinator.")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

query = st.chat_input("Ask an internship-related question...")
if query:
    st.session_state.messages.append({"role": "user", "content": query})
    match, score = find_answer(query, knowledge)
    if match:
        response = match["answer"] + f"\n\n_Reference topic: {match['category']} · Match score: {score:.2f}_"
    else:
        response = ("I couldn't find a confident answer in the sample knowledge base. "
                    "Please rephrase your question or contact your internship mentor/coordinator "
                    "through the official support channel.")
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()
