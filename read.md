# AI News Context Assistant

A Chrome extension + FastAPI backend that helps readers understand news articles by answering questions using the article first and external background only when necessary.

## Features
- Article-first answering (no hallucination)
- External background fallback for missing context
- Clear source labeling
- Chrome extension popup UI
- FastAPI backend
- OpenRouter LLM integration

## How it works
1. Extracts article text from the active tab
2. Analyzes whether the article can answer the question
3. Answers from the article if possible
4. Falls back to external AI only when needed
5. Rejects unrelated questions

## Tech Stack
- Chrome Extension (Manifest V3)
- JavaScript
- FastAPI
- Python
- OpenRouter API

## How to Run
1. Start backend:
```bash
uvicorn app:app
