# Beginner Guide

## What is an LLM or SLM?
A language model predicts the next word or token. An LLM is large and needs major resources. An SLM is smaller and can run locally. This project does not train a model; Ollama runs a pre-trained model.

## Ollama
Ollama is a local model runner. It exposes a simple API on port 11434 and can use the GPU.

## MongoDB
MongoDB stores data in documents inside collections. Think of a database as a filing cabinet, a collection as a drawer, and a document as one folder card.

## FastAPI and Streamlit
FastAPI provides the backend routes. Streamlit provides the chat webpage.

## Git and GitHub
Git is local save-history. GitHub stores that history online. Use `git status`, `git add`, `git commit`, `git push`, and `git pull`.

## View MongoDB with Compass
1. Run `winget install MongoDB.Compass.Full`.
2. Open Compass.
3. Connect to `mongodb://localhost:27017`.
4. Open `chatapp`, then `conversations` or `messages`.
