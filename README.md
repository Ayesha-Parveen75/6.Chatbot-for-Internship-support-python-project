# Chatbot for Internship Support

A beginner-friendly Python chatbot prototype that answers internship-related questions using a local FAQ and sample support-ticket knowledge base.

## Objective
Develop an AI-style support chatbot that helps interns with common queries about onboarding, task submissions, attendance, mentor communication, certificates, and technical setup.

## Features
- Streamlit chat interface
- Local CSV FAQ and sample ticket knowledge
- Keyword-overlap matching to retrieve the closest answer
- Fallback message when no suitable answer is found
- Clear chat option
- Runs locally; no API key required

## Project files
- `app.py` — Streamlit application
- `faq_dataset.csv` — example FAQ entries
- `support_tickets.csv` — fictional sample tickets and resolutions
- `requirements.txt` — dependencies

## Run locally
1. Install Python 3.9+.
2. Extract the project ZIP and open a terminal in this folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   streamlit run app.py
   ```
5. Open the local address shown (typically `http://localhost:8501`).

## Example questions
- How do I submit my task?
- What should I do if my task is rejected?
- How can I check attendance?
- How do I get my certificate?
- I cannot access a tool or website.

## Dataset note
The CSV files contain fictional demonstration data, not actual Internnee.pk policies or real support records. Responses are generic examples. Confirm deadlines, attendance, certificate rules, and submission requirements using official program guidance. Do not add real support tickets without permission and anonymize personal information first.

## Model limitation
This prototype is a retrieval chatbot using simple token overlap, not a trained GPT, Rasa, or Hugging Face model. It is intended as a learning demonstration. You can later improve it using TF-IDF, sentence embeddings, Rasa intents, or a transformer model.

## GitHub repository suggestion
`chatbot-for-internship-support`
