# RAG Claim Gating (From Scratch)

This project implements claim-level answerability gating for Retrieval-Augmented Generation (RAG).

## Goal
Prevent hallucinations by allowing an answer **only if every factual claim is explicitly supported by retrieved context**.

## What this is NOT
- Not a LangChain demo
- Not a vector database tutorial
- Not agent-based

## Core Concepts
- Claim extraction
- Claim verification
- Binary answerability gate
- Explicit "I don't know" fallback

## Structure
- `main.py` — Orchestration
- `llm.py` — LLM adapter (stub → real)
- `prompts.py` — Prompt contracts
- `gate.py` — Deterministic claim gating logic