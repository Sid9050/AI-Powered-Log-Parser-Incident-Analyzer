# 🚨 AI Incident Commander

LLM-powered Log Analysis & Incident Management System

## Overview
AI Incident Commander parses production logs, detects incidents, identifies root causes, evaluates security risks, assigns severity, and stores incidents in PostgreSQL.

## Tech Stack
- FastAPI
- PostgreSQL
- HuggingFace Router (LLaMA 3.1)
- Python

## Setup
1. Install dependencies
pip install -r requirements.txt

2. Create database
psql -U postgres
CREATE DATABASE incidents;

3. Load schema
psql -U postgres -d incidents -f schema.sql

4. Configure .env
HF_TOKEN=your_token
DATABASE_URL=postgresql://postgres:password@localhost:5432/incidents

5. Run server
uvicorn main:app --reload

## API
POST /analyze
GET /incident/{id}

## Author
Siddharth Chawla
