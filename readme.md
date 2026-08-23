# AI Document Analyzer

A lightweight local document analysis application using:

- Python
- Streamlit
- Ollama
- Llama 3.2 3B
- PyMuPDF
- python-docx

## Features

- Upload PDF documents
- Upload DOCX documents
- Extract document text
- Ask questions about documents
- Generate document summaries
- Run AI locally using Ollama

## Architecture

PDF/DOCX
    ↓
PyMuPDF / python-docx
    ↓
Python
    ↓
Ollama
    ↓
Llama 3.2 3B
    ↓
AI Response
    ↓
Streamlit UI

## Requirements

- Windows 10/11
- Python 3.x
- Ollama
- Llama 3.2 3B
- 8 GB RAM or more

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd document-analyzer
```

## To Run
python -m streamlit run app.py