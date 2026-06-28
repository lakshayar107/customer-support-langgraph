# AI-Powered Customer Support Automation System using LangGraph

## Project Overview

This project implements an AI-Powered Customer Support Automation System for ABC Technologies using LangGraph, LangChain, Ollama, ChromaDB, and SQLite.

The system automates customer support by classifying customer queries, routing them to the appropriate department, retrieving relevant information using Retrieval-Augmented Generation (RAG), storing customer conversation history, handling human approval for high-risk requests, and generating professional responses using an AI supervisor.

---

## Features

* Intent Classification
* Department Routing
* Sales Support Agent
* Technical Support Agent
* Billing Support Agent
* Account Support Agent
* Retrieval-Augmented Generation (RAG)
* SQLite Conversation Memory
* Human-in-the-Loop Approval
* Supervisor Agent
* LangGraph Workflow

---

## Technologies Used

* Python
* LangGraph
* LangChain
* Ollama (Qwen2.5:3B)
* ChromaDB
* HuggingFace Embeddings
* SQLite

---

## Project Structure

```
customer_support_system/

├── documents/
├── chroma_db/
├── customer_support.py
├── rag_setup.py
├── rag_test.py
├── memory_demo.py
├── human_approval.py
├── supervisor.py
├── final_customer_support.py
├── memory.db
├── requirements.txt
└── README.md
```

---

## How to Run

### Install Dependencies

```
pip install -r requirements.txt
```

### Create RAG Database

```
python rag_setup.py
```

### Test Retrieval

```
python rag_test.py
```

### Test Memory

```
python memory_demo.py
```

### Test Human Approval

```
python human_approval.py
```

### Test Supervisor

```
python supervisor.py
```

### Run Final Project

```
python final_customer_support.py
```

---

## Author

Lakshaya R

Integrated M.Tech Software Engineering

VIT Vellore
