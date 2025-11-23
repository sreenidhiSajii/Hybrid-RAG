<<<<<<< HEAD
<<<<<<< HEAD
Hybrid Support Bot — Advanced RAG System
A metadata-aware Retrieval-Augmented Generation project using FAISS + SentenceTransformers.
________________________________________
Overview

This project is an AI-powered Support Bot that answers questions from a product manual PDF using a Retrieval-Augmented Generation (RAG) pipeline.
It extracts text from a PDF, creates chunk embeddings, saves them into a FAISS index, and answers user questions through a FastAPI server.
This system is optimized to return accurate, document-based answers and responds “I don’t know” when the answer isn’t present — ensuring reliability.
________________________________________
Key Features

✔ PDF text extraction & cleaning
✔ Chunking with page-level metadata
✔ SentenceTransformers embeddings
✔ FAISS similarity search
✔ FastAPI query endpoint
✔ Automatic “I don’t know” when confidence is low
✔ Supports multiple custom questions
✔ Works completely offline after setup
✔ Organized project structure (easy for evaluators)
________________________________________
Project Structure

hybrid-rag/
│── ingest.py
│── query_api.py
│── test_query.py
│── requirements.txt
│── demo_screenshots/
│     ├── ingest_success.png
│     ├── index_files.png
│     ├── api_running.png
│     └── correct_answer.png
│── index/   (auto-generated)
│── README.md
________________________________________
Installation

1️⃣ Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate
2️⃣ Install all requirements
pip install -r requirements.txt
________________________________________
PDF Ingestion & Index Building

Place your PDF (example: user_manual.pdf) anywhere and run:
python ingest.py --pdf "C:\Users\sreen\Downloads\user_manuel.pdf" --index_dir ./index
Expected output:
•	Text extraction success
•	Chunk creation
•	FAISS index + metadata saved
•	index/ folder created with:
faiss.index
metadatas.json
________________________________________
Start FastAPI Server

Run:
python query_api.py --index_dir ./index --port 8000
Expected output:
Uvicorn running on http://0.0.0.0:8000
Keep this window running.
________________________________________
Test the System with Questions

In a new terminal (same venv):
python test_query.py
You can modify the question inside test_query.py like:
question = "What is Smart View?"
Output example:
{
  "answer": "Based on the manual: Smart View is...",
  "num_chunks_returned": 3
}
If answer not found:
{
  "answer": "I don't know"
}
This proves your “I don’t know” logic works correctly.
________________________________________
Demo Screenshots

Add screenshots inside demo_screenshots/ and use these:
📌 Ingestion Success
📌 Index Files Generated
📌 API Running Successfully
📌 Correct Answer Returned
________________________________________
Tech Stack

•	Python 3.10+
•	FAISS (Vector Search)
•	SentenceTransformers (all-MiniLM-L6-v2)
•	FastAPI (API Backend)
•	Uvicorn (Server)
•	PyPDF2 (PDF extraction)
•	NumPy
•	JSON Metadata Store
________________________________________
How It Works (Simple Explanation)

1.	Extract PDF → clean text → split into chunks
2.	Convert chunks to embeddings
3.	Store vectors inside FAISS index
4.	User sends question → embed → search FAISS
5.	Return best-matching chunk
6.	If similarity score < threshold → returns "I don't know"
________________________________________
Screenshots

these are the screenshots:
✔ ingest_success.png
✔ index_files.png
✔ api_running.png
✔ correct_answer.png
________________________________________
Author

Sreenidhi Saji



=======
# Hybrid-RAG
Hybrid RAG Support Bot – AI &amp; Automation Internship Challenge
>>>>>>> c2b016205f84c699396ca74da837d523727c719e
=======
# Hybrid-RAG
Hybrid RAG Support Bot – AI &amp; Automation Internship Challenge
>>>>>>> c2b016205f84c699396ca74da837d523727c719e
