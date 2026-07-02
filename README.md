# 🎬 CineExtract

CineExtract is an AI-powered Movie Information Extractor built using **Python**, **LangChain**, **Mistral AI**, **Pydantic**, and **Streamlit**. It converts unstructured movie descriptions into structured JSON output with validated fields.

---

## ✨ Features

- Extracts movie information from plain text
- Generates structured JSON output
- Validates responses using Pydantic
- Simple and interactive Streamlit interface
- Handles missing information gracefully

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Mistral AI
- Pydantic
- python-dotenv

---

## 📋 Extracted Information

The application extracts the following details:

- Movie Title
- Release Year
- Genre
- Director
- Cast
- Rating
- Summary

---

## 📸 Demo

Paste a movie paragraph into the text box and click **Extract**.

### Example Input

> Inception is a 2010 science fiction film directed by Christopher Nolan. It stars Leonardo DiCaprio, Joseph Gordon-Levitt, Tom Hardy, Elliot Page, and Ken Watanabe. The story follows Dom Cobb, a skilled thief who enters people's dreams to steal secrets and is given the chance to erase his criminal record by planting an idea into someone's subconscious.

### Example Output

```json
{
  "title": "Inception",
  "release_year": 2010,
  "genre": [
    "Science Fiction",
    "Action"
  ],
  "director": "Christopher Nolan",
  "cast": [
    "Leonardo DiCaprio",
    "Joseph Gordon-Levitt",
    "Tom Hardy",
    "Elliot Page",
    "Ken Watanabe"
  ],
  "rating": null,
  "summary": "A skilled thief enters dreams to plant an idea into a target's subconscious."
}
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/prajnarao24/CineExtract.git
cd CineExtract
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the environment

**Windows**

```bash
.venv\Scripts\activate
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
CineExtract/
│── app.py
│── requirements.txt
│── .env.example
│── README.md
└── assets/
```

---

