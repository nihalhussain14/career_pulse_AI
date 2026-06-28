# CareerPulse AI — Job Intelligence Platform

An AI-powered career intelligence web app built with **Python (Flask)** and **Google Gemini API**, developed as a capstone project for the **Google x Kaggle "Agents for Good" Intensive**. This platform directly addresses societal challenges in education and employment by bridging the academic-to-industry transition for graduates and career-switchers.

## Features

- 💰 **Salary Insights:** Broken down by experience level (entry / mid / senior) with a personalized income estimate.
- 📈 **Market Demand & Future Outlook:** Macro industry landscape evaluation with a predictive 3-to-5 year trajectory.
- 🏢 **Top Hiring Companies:** Target ecosystem mapping categorization (Startups, FAANG, Enterprises, Mid-size).
- ⚙️ **Tech Stack Analysis:** Identification of current and booming languages, frameworks, and tools (categorized by Rising / Stable / Declining trends).
- 📉 **Layoff Risk Analysis:** Transparent market reality mapping detailing affected companies and resilient safe niches.
- 🎯 **Personalized Skill Gap Mitigation:** Actionable technical recommendations and targeted certification tracks.
- 🔖 **Targeted Roles:** Concrete job titles to target mapped alongside remote work availability.
- 💡 **Interview Prep Framework:** Curated, domain-specific interview tips tailored to your exact experience level.

---

## Quick Setup

### 1. Clone / Copy the project

```
job-ai-app/
├── app.py
├── requirements.txt
├── .env.example
└── templates/
    └── index.html
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```
GEMINI_API_KEY=your_gemini_api_key_here
SECRET_KEY=any_random_secret_string
```

#### Getting a Gemini API Key

1. Go to https://aistudio.google.com/
2. Click **Get API Key** → **Create API key**
3. Copy the key into `.env`

### 4. Run the app

```bash
python app.py
```

Open **http://localhost:5000** in your browser.

---

## API Endpoints

| Method | Endpoint       | Description                  |
| ------ | -------------- | ---------------------------- |
| GET    | `/`            | Main UI                      |
| POST   | `/api/analyze` | Analyze a domain (JSON body) |

### POST `/api/analyze` body

```json
{
  "domain": "Machine Learning Engineer",
  "experience": "3-5 years",
  "location": "India",
  "skills": "Python, TensorFlow, SQL"
}
```

---

## Tech Stack

| Layer    | Technology              |
| -------- | ----------------------- |
| Backend  | Python 3.10+ / Flask    |
| AI       | Google Gemini 2.5 Flash |
| Frontend | Vanilla HTML/CSS/JS     |
| Fonts    | Syne + DM Sans          |
