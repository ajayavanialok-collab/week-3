# Week 3 Submission – Research Assistant

## Introduction

In this week's assignment, I extended my Week 2 chatbot by adding a simple Research Assistant using the RAG (Retrieval-Augmented Generation) approach. The chatbot can now read information from a PDF document and answer questions based on its contents instead of only relying on the language model.

---

## Features

- Loads PDF documents.
- Splits the document into smaller chunks.
- Stores the chunks in a vector database.
- Retrieves the most relevant information for a user's question.
- Uses the retrieved context to generate accurate answers.
- Supports multi-turn conversation from the previous week's chatbot.

---

## Project Structure

```
week3/
│
├── data/
├── vector_store/
├── agent.py
├── ingest.py
├── main_tui.py
├── tools.py
├── requirements.txt
└── submission.md
```

---

## How It Works

1. Place the PDF inside the `data` folder.
2. Run `ingest.py` to process the PDF and create the vector database.
3. Run `main_tui.py` to start the chatbot.
4. Ask questions related to the uploaded document.
5. The chatbot searches the document and generates an answer using the retrieved information.

---

## Libraries Used

- openai
- python-dotenv
- langchain
- langchain-community
- chromadb
- pypdf

---

## Setup

Install the required packages:

```bash
pip install -r requirements.txt
```

Add your OpenRouter API key in a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key
```

Create the vector database:

```bash
python ingest.py
```

Run the chatbot:

```bash
python main_tui.py
```

---

## Sample Questions

- What is Git?
- Explain git clone.
- What does git log do?
- How do I merge branches?
- What is git rebase?
- Summarize the document.

---

## Challenges

While building this project, I faced a few issues related to PDF loading, library compatibility, and creating the vector database. After fixing them, I understood how document retrieval works and how it improves the chatbot's responses.

---

## Learning

This assignment helped me understand the basics of RAG, document chunking, embeddings, and vector databases. I also learned how to combine document retrieval with the chatbot built in Week 2 to answer questions from uploaded PDFs.