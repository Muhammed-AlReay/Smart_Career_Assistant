# 💼 Smart Career Assistant (RAG + LLM + AI System)

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)
![FAISS](https://img.shields.io/badge/VectorDB-FAISS-orange.svg)
![LLM](https://img.shields.io/badge/LLM-Mistral7B-green.svg)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen.svg)

---

## 🚀 Overview

**Smart Career Assistant** is an AI-powered system that helps users analyze resumes, generate job descriptions, identify skill gaps, and match candidates to jobs using:

- 🧠 Retrieval-Augmented Generation (RAG)
- 🤖 Large Language Models (Mistral-7B Instruct)
- 🔍 Semantic Search (FAISS + Sentence Transformers)
- 📊 Machine Learning + Rule-based Intelligence

---

## 🧠 Architecture

![Architecture](architecture.png)

---

## ✨ Key Features

### 💬 1. Resume Q&A (RAG System)
Ask questions about resumes and get AI-powered answers grounded in real data.

---

### 📄 2. Job Description Generator
Generate professional job descriptions from:
- Title
- Responsibilities
- Requirements

---

### 🔍 3. Skill Gap Analysis
Compare:
- Resume skills
- Job requirements  
- Missing skills detection

---

### 🎯 4. Job Matching Engine
Compute semantic similarity between resumes and job descriptions using embeddings.

---

## 🧩 System Pipeline

---

## 🛠️ Tech Stack

- Python 🐍
- Pandas / NumPy
- Scikit-learn
- TensorFlow / Keras
- NLTK
- Sentence Transformers
- FAISS (Vector DB)
- Mistral-7B (LLM)
- Streamlit (UI)
- PDFPlumber

---

## 📊 Core Capabilities

| Feature | Type |
|--------|------|
| Resume Q&A | RAG System |
| Job Generation | LLM Prompt Engineering |
| Skill Gap Analysis | Rule-based NLP |
| Job Matching | Embedding Similarity |

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/smart-career-assistant.git
cd smart-career-assistant

pip install -r requirements.txt
streamlit run app.py