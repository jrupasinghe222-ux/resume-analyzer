# 📄 AI Resume Analyzer

An NLP-powered application that analyzes how well a resume matches a job description using **TF-IDF Vectorization**, **Cosine Similarity**, and **Skill Matching**.

The application provides a match score, identifies matched skills, and highlights missing skills to help job seekers improve their resumes.

## Live Demo

**Streamlit App:**  
https://resume-analyzer-6sutqfyfmxptrtgzjj7zkx.streamlit.app/

## Application Preview
<img width="956" height="852" alt="image" src="https://github.com/user-attachments/assets/5f399edd-b796-45df-8ecb-37587fdf56bd" />

<img width="858" height="650" alt="image" src="https://github.com/user-attachments/assets/e2725089-45da-4fbe-920a-bac765b90274" />


## Features

- Compare resumes with job descriptions
- Skill extraction using a custom skill database
- TF-IDF vectorization
- Cosine similarity scoring
- Matched skills detection
- Missing skills identification
- REST API built with FastAPI
- Interactive frontend built with Streamlit


## Machine Learning / NLP Concepts

This project demonstrates:

- Text preprocessing
- Tokenization concepts
- Stop word removal
- TF-IDF Vectorization
- Cosine Similarity
- Feature Extraction
- Set Operations for Skill Matching


## Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| NLP | Scikit-learn |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Server | Uvicorn |
| Version Control | Git & GitHub |

## How It Works

1. User pastes a resume.
2. User pastes a job description.
3. Text is preprocessed.
4. Skills are extracted.
5. TF-IDF vectors are created.
6. Cosine Similarity calculates the semantic similarity.
7. Matched and missing skills are identified.
8. Results are displayed in the Streamlit interface.

## Running Locally

### Clone the repository

```bash
git clone https://github.com/yourusername/resume-analyzer.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the FastAPI backend

```bash
uvicorn app.main:app --reload
```

### Run the Streamlit frontend

```bash
streamlit run streamlit_app.py
```

---

## Example Output

```json
{
    "match_score": 76.54,
    "matched_skills": [
        "python",
        "docker",
        "aws"
    ],
    "missing_skills": [
        "tensorflow",
        "kubernetes"
    ]
}
```
