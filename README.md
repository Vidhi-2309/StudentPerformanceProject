# 🎓 Student Performance Analysis & AI Dashboard

<div align="center">

### Turning Student Data into Meaningful Insights 📊

An end-to-end Python data analytics project that explores student academic performance through Exploratory Data Analysis, data visualization, an interactive FastAPI dashboard, and a Generative AI assistant.

[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)](https://pandas.pydata.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?style=for-the-badge&logo=numpy)](https://numpy.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-76B900?style=for-the-badge)](https://seaborn.pydata.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

**[Explore Repository](https://github.com/Vidhi-2309/StudentPerformanceProject)**

</div>

---

## 📌 Table of Contents

<details open>
<summary><b>Click to expand navigation</b></summary>

1. [Project Overview](#-project-overview)
2. [Project Objectives](#-project-objectives)
3. [Dataset Information](#-dataset-information)
4. [Technologies Used](#-technologies-used)
5. [Project Features](#-project-features)
6. [Project Architecture](#-project-architecture)
7. [Project Structure](#-project-structure)
8. [Installation and Setup](#-installation-and-setup)
9. [Running the Application](#-running-the-application)
10. [API Endpoints](#-api-endpoints)
11. [Key EDA Findings](#-key-eda-findings)
12. [Future Improvements](#-future-improvements)
13. [Learning Outcomes](#-learning-outcomes)
14. [Author](#-author)

</details>

---

## 📖 Project Overview

Student Performance Analysis is a data analytics project designed to explore academic performance using Python.

The project analyzes students' mathematics, reading, and writing scores and investigates how different educational and demographic factors relate to academic performance.

It also includes **StudentIQ**, an interactive web dashboard built using FastAPI, Chart.js, and JavaScript.

A Generative AI assistant powered by Groq allows users to ask questions about the dataset in natural language.

The project combines data analysis, visualization, backend development, and Generative AI into one portfolio project.

## 🎯 Project Objectives

- Understand and explore student academic performance.
- Perform data cleaning and preprocessing.
- Identify categorical and numerical variables.
- Analyze missing values and duplicate records.
- Calculate descriptive statistics.
- Create total-score and average-score features.
- Explore relationships between student characteristics and academic scores.
- Build meaningful data visualizations.
- Develop an interactive dashboard using FastAPI.
- Integrate a Generative AI assistant for data-related questions.

## 📊 Dataset Information

The project uses a student performance dataset containing:

| Dataset Information | Details |
|---|---|
| Total records | 1,000 |
| Original columns | 8 |
| Categorical columns | 5 |
| Numerical columns | 3 |
| Missing values | 0 |
| Duplicate records | 0 |

### Dataset Features

| Column | Description | Type |
|---|---|---|
| gender | Student gender | Categorical |
| race_ethnicity | Race/ethnicity group | Categorical |
| parental_level_of_education | Parental education | Categorical |
| lunch | Lunch category | Categorical |
| test_preparation_course | Test preparation status | Categorical |
| math_score | Mathematics score | Numerical |
| reading_score | Reading score | Numerical |
| writing_score | Writing score | Numerical |

### Feature Engineering

Two additional features are created:

**1. Total Score**

```python
df['total_score'] = df[
    ['math_score', 'reading_score', 'writing_score']
].sum(axis=1)
```

**2. Average Score**

```python
df['average_score'] = df[
    ['math_score', 'reading_score', 'writing_score']
].mean(axis=1).round(2)
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Exploratory analysis |
| FastAPI | Backend API development |
| HTML & CSS | Frontend structure and styling |
| JavaScript | Interactive functionality |
| Chart.js | Interactive charts |
| LangChain | LLM integration |
| Groq | Generative AI inference |
| Git & GitHub | Version control |

## ✨ Project Features

### 1. Exploratory Data Analysis

- Dataset inspection using `head()`, `shape()` and `info()`.
- Missing-value analysis.
- Duplicate detection.
- Categorical and numerical column separation.
- Descriptive statistics.
- Skewness analysis.
- Feature engineering.

### 2. Data Visualization

- Average score distribution.
- Gender-wise performance comparison.
- Lunch-type comparison.
- Parental education analysis.
- Score distribution using histograms and KDE plots.

### 3. Interactive StudentIQ Dashboard

The FastAPI web application includes:

- Dynamic student performance statistics.
- Overall average score.
- Subject-wise performance charts.
- Student performance distribution.
- Gender-wise comparison.
- Test preparation comparison.
- Interactive filters.
- Student records table.
- CSV export functionality.

### 4. Generative AI Assistant

The AI assistant allows users to ask questions such as:

- Which subject has the highest average score?
- How does test preparation relate to student performance?
- What is the overall average score?
- Summarize the current student performance.

The assistant uses the current dashboard filters and dataset statistics when generating responses.

**Note:** A Groq API key is optional. Without it, the application uses a basic dataset-analysis fallback.

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[Student Performance Dataset CSV] --> B[Pandas Data Processing]
    B --> C[Exploratory Data Analysis]
    C --> D[Statistical Analysis]
    C --> E[Data Visualization]
    B --> F[FastAPI Backend]
    F --> G[Dashboard APIs]
    F --> H[AI Assistant API]
    G --> I[Interactive StudentIQ Dashboard]
    H --> J[LangChain + Groq]
    J --> I
    I --> K[Charts and Student Records]
```

## 📁 Project Structure

```text
StudentPerformanceProject/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   └── static/
│       ├── index.html
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── script.js
│
├── src/
│   ├── Data/
│   │   └── data.csv
│   │
│   ├── notebook/
│   │   ├── EDA_analysis.ipynb
│   │   ├── model.ipynb
│   │   └── Report.md
│   │
│   └── studentperformanceproject/
│       └── __init__.py
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Vidhi-2309/StudentPerformanceProject.git
```

### Step 2: Navigate to the Project

```bash
cd StudentPerformanceProject
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install the additional web application and AI dependencies:

```bash
pip install fastapi uvicorn python-dotenv langchain-core langchain-groq
```

### Step 5: Configure Environment Variables (Optional)

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Keep your API key private. Never upload your `.env` file to GitHub.

## 🚀 Running the Application

Start the FastAPI server:

```bash
python -m uvicorn app.main:app --reload
```

Open the following URLs in your browser:

| Service | URL |
|---|---|
| StudentIQ Dashboard | http://127.0.0.1:8000 |
| API Documentation | http://127.0.0.1:8000/docs |
| Alternative API Docs | http://127.0.0.1:8000/redoc |

**Important:** Keep `data.csv` inside `src/Data/` because the application expects that exact location.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Opens the dashboard |
| GET | `/api/options` | Returns filter options |
| GET | `/api/dashboard` | Returns dashboard statistics |
| GET | `/api/students` | Returns student records |
| POST | `/api/chat` | Sends questions to the AI assistant |

### Example API Request

```json
{
    "question": "Which subject has the highest average score?",
    "filters": {
        "gender": "All",
        "group": "All",
        "lunch": "All",
        "preparation": "All",
        "search": ""
    }
}
```

## 🔍 Key EDA Findings

Based on the exploratory analysis:

| Observation | Result |
|---|---:|
| Total students | 1,000 |
| Female students | 518 |
| Male students | 482 |
| Missing values | 0 |
| Duplicate records | 0 |
| Students scoring 100 in reading | 17 |
| Students scoring 20 or below in reading | 1 |
| Mathematics skewness | -0.2789 |

### Important Insights

- The dataset contains a relatively balanced gender distribution.
- Mathematics scores show a slight negative skew.
- Students with standard lunch tend to have higher average scores in the exploratory visual analysis.
- Average scores were explored across gender and parental education groups.

These are descriptive observations, not proof of causal relationships.

## 🔮 Future Improvements

- [ ] Add more advanced statistical analysis.
- [ ] Improve the predictive modeling workflow.
- [ ] Add model evaluation metrics.
- [ ] Implement more interactive visualizations.
- [ ] Add downloadable analytical reports.
- [ ] Improve AI assistant response capabilities.
- [ ] Deploy the application online.
- [ ] Add automated testing.
- [ ] Add database integration.

## 🎓 Learning Outcomes

Through this project, I practiced:

- Python programming.
- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Pandas and NumPy.
- Statistical analysis.
- Data visualization.
- Feature engineering.
- FastAPI development.
- REST API integration.
- Frontend and backend integration.
- Generative AI integration.
- Git and GitHub version control.

## 👩‍💻 Author

**Vidhi Tiwari**

Aspiring Data Scientist | Python | Data Analytics | Machine Learning | Generative AI

GitHub: [@Vidhi-2309](https://github.com/Vidhi-2309)

Project Repository: [StudentPerformanceProject](https://github.com/Vidhi-2309/StudentPerformanceProject)

---

<div align="center">

### ⭐ If you find this project interesting, consider giving it a star!

**Made with ❤️ using Python and Data Science**

</div>
