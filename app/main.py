from pathlib import Path
from typing import Optional
import os
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "src" / "Data" / "data.csv"
app = FastAPI(title="Student Performance AI", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "app" / "static"), name="static")

REQUIRED = [
    "gender", "race_ethnicity", "parental_level_of_education", "lunch",
    "test_preparation_course", "math_score", "reading_score", "writing_score"
]

def load_data():
    if not DATA_PATH.exists():
        raise RuntimeError(f"Dataset not found: {DATA_PATH}. Place data.csv inside the data folder.")
    data = pd.read_csv(DATA_PATH)
    missing = [c for c in REQUIRED if c not in data.columns]
    if missing:
        raise RuntimeError(f"Dataset is missing required columns: {missing}")
    for col in ["math_score", "reading_score", "writing_score"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=["math_score", "reading_score", "writing_score"]).copy()
    data["average_score"] = data[["math_score", "reading_score", "writing_score"]].mean(axis=1).round(2)
    data["performance"] = pd.cut(
        data["average_score"], bins=[-1, 39, 59, 79, 100],
        labels=["Needs support", "Developing", "Good", "Excellent"]
    ).astype(str)
    return data

df = load_data()

def filtered_data(gender=None, group=None, lunch=None, preparation=None, search=None):
    data = df.copy()
    if gender and gender != "All": data = data[data.gender == gender]
    if group and group != "All": data = data[data.race_ethnicity == group]
    if lunch and lunch != "All": data = data[data.lunch == lunch]
    if preparation and preparation != "All":
        data = data[data.test_preparation_course == preparation]
    if search:
        term = search.strip().lower()
        mask = data.astype(str).apply(lambda col: col.str.lower().str.contains(term, na=False)).any(axis=1)
        data = data[mask]
    return data

def filters(gender=None, group=None, lunch=None, preparation=None, search=None):
    return dict(gender=gender, group=group, lunch=lunch, preparation=preparation, search=search)

@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "app" / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/api/options")
def get_options():
    return {
        "gender": ["All"] + sorted(df.gender.dropna().unique().tolist()),
        "group": ["All"] + sorted(df.race_ethnicity.dropna().unique().tolist()),
        "lunch": ["All"] + sorted(df.lunch.dropna().unique().tolist()),
        "preparation": ["All"] + sorted(df.test_preparation_course.dropna().unique().tolist())
    }

@app.get("/api/dashboard")
def dashboard(
    gender: Optional[str] = None, group: Optional[str] = None,
    lunch: Optional[str] = None, preparation: Optional[str] = None,
    search: Optional[str] = None
):
    data = filtered_data(**filters(gender, group, lunch, preparation, search))
    if data.empty:
        return {"count": 0, "averages": {}, "performance": {}, "subjects": [], "by_gender": [], "by_preparation": []}
    subjects = ["math_score", "reading_score", "writing_score"]
    return {
        "count": int(len(data)),
        "averages": {s.replace("_score", "").title(): round(float(data[s].mean()), 2) for s in subjects},
        "overall_average": round(float(data.average_score.mean()), 2),
        "top_subject": data[subjects].mean().idxmax().replace("_score", "").title(),
        "performance": {str(k): int(v) for k, v in data.performance.value_counts().reindex(
            ["Excellent", "Good", "Developing", "Needs support"], fill_value=0).items()},
        "subjects": [{"subject": s.replace("_score", "").title(), "average": round(float(data[s].mean()), 2)} for s in subjects],
        "by_gender": [{"gender": str(k), "average": round(float(v), 2)} for k, v in data.groupby("gender").average_score.mean().items()],
        "by_preparation": [{"preparation": str(k), "average": round(float(v), 2)} for k, v in data.groupby("test_preparation_course").average_score.mean().items()],
        "score_trend": [{"student": int(i + 1), "average": float(v)} for i, v in enumerate(data.average_score.head(30).tolist())]
    }

@app.get("/api/students")
def students(
    gender: Optional[str] = None, group: Optional[str] = None,
    lunch: Optional[str] = None, preparation: Optional[str] = None,
    search: Optional[str] = None, limit: int = Query(100, ge=1, le=1000)
):
    data = filtered_data(**filters(gender, group, lunch, preparation, search)).head(limit).copy()
    return {"total": int(len(filtered_data(**filters(gender, group, lunch, preparation, search)))),
            "students": data[["gender", "race_ethnicity", "parental_level_of_education", "lunch",
            "test_preparation_course", "math_score", "reading_score", "writing_score",
            "average_score", "performance"]].to_dict(orient="records")}

class ChatRequest(BaseModel):
    question: str
    filters: dict = {}

@app.post("/api/chat")
def chat(payload: ChatRequest):
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Please enter a question.")
    f = payload.filters or {}
    data = filtered_data(
        gender=f.get("gender"), group=f.get("group"), lunch=f.get("lunch"),
        preparation=f.get("preparation"), search=f.get("search")
    )
    if data.empty:
        return {"answer": "No student records match the current filters. Try clearing one or more filters."}

    stats = {
        "students_in_current_filter": int(len(data)),
        "average_math": round(float(data.math_score.mean()), 2),
        "average_reading": round(float(data.reading_score.mean()), 2),
        "average_writing": round(float(data.writing_score.mean()), 2),
        "overall_average": round(float(data.average_score.mean()), 2),
        "performance_counts": {str(k): int(v) for k, v in data.performance.value_counts().items()},
        "average_by_preparation": {str(k): round(float(v), 2) for k, v in data.groupby("test_preparation_course").average_score.mean().items()},
        "average_by_gender": {str(k): round(float(v), 2) for k, v in data.groupby("gender").average_score.mean().items()}
    }

    api_key = os.getenv("GROQ_API_KEY")
    if api_key:
        try:
            from langchain_groq import ChatGroq
            from langchain_core.messages import SystemMessage, HumanMessage
            llm = ChatGroq(
                model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
                temperature=0.3,
                api_key=api_key
            )
            system = (
                "You are a helpful student performance data analyst. Answer in simple, clear language. "
                "Use only the supplied dataset summary; do not invent student-level facts or claim causation. "
                "Explain patterns carefully and suggest practical learning support where relevant."
            )
            response = llm.invoke([
                SystemMessage(content=system),
                HumanMessage(content=f"Dataset summary: {stats}\nUser question: {question}")
            ])
            return {"answer": response.content, "source": "Groq AI"}
        except Exception as exc:
            return {"answer": f"AI connection failed: {str(exc)}. Check your GROQ_API_KEY and model setting.", "source": "error"}

    # Useful fallback so the app still works before an API key is configured.
    if "average" in question.lower() or "score" in question.lower():
        answer = (f"For the current filters, {len(data)} students are included. "
                  f"The average scores are Math {stats['average_math']}, Reading {stats['average_reading']}, "
                  f"and Writing {stats['average_writing']}. Overall average: {stats['overall_average']}.")
    else:
        answer = (f"I can analyze {len(data)} students. Current averages: Math {stats['average_math']}, "
                  f"Reading {stats['average_reading']}, Writing {stats['average_writing']}. "
                  "Add a GROQ_API_KEY in your .env file to enable conversational AI answers.")
    return {"answer": answer, "source": "Dataset analysis"}
