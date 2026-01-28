# To-Do App API (FastAPI)

## Overview
A RESTful To-Do application built using FastAPI, SQLAlchemy, and SQLite.

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate


### 2. Install Dependencies
pip install -r requirements.txt

### 3. Run the Server
uvicorn app.main:app --reload


Visit: http://127.0.0.1:8000/docs

### 4. Run Tests
pytest