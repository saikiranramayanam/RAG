# Multimodal RAG System

## Overview
This project implements a Retrieval-Augmented Generation (RAG) system that can understand text, images, and tables.

## Features
- PDF, image, and text ingestion
- OCR using Tesseract
- Multimodal embeddings using CLIP
- Vector database using ChromaDB
- Cross-modal retrieval
- Vision-language generation using LLaVA
- FastAPI interface

## Setup

```bash
pip install -r requirements.txt
Run API
uvicorn api.main:app --reload
Example Query
{
 "query": "What does the chart show?"
}
Tech Stack

Python

PyMuPDF

Tesseract OCR

CLIP (sentence-transformers)

ChromaDB

LLaVA

FastAPI


---

# Step 7 — Create ARCHITECTURE.md

```md
# System Architecture

## Pipeline

Documents → Ingestion → OCR → Embeddings → Vector DB → Retriever → LLaVA → Answer

## Components

- Ingestion: Extract text, images
- Embeddings: CLIP model
- Vector Store: ChromaDB
- Retriever: Similarity search
- Generator: LLaVA

## Design

- Modular pipeline
- Multimodal support
- Metadata-based retrieval