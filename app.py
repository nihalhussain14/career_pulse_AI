import os
import json
import re
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "jobai-secret-2024")

# ── Gemini setup ──────────────────────────────────────────────────
genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
model = genai.GenerativeModel("gemini-2.5-flash")

# ── Prompt builder ────────────────────────────────────────────────
def build_prompt(domain: str, experience: str, location: str, skills: str) -> str:
    return f"""
You are a professional career intelligence analyst. A job seeker has provided the following details:

- Domain / Role: {domain}
- Years of Experience: {experience}
- Location / Preference: {location}
- Current Skills: {skills}

Provide a comprehensive, data-driven career intelligence report strictly as a JSON object.
Do NOT include any text outside the JSON. Do NOT wrap in markdown code fences.

Return exactly this structure:
{{
  "domain_overview": {{
    "title": "string — full domain name",
    "summary": "string — 2-3 sentence overview of this career field",
    "demand_level": "High | Medium | Low",
    "future_outlook": "string — 2-3 sentence future outlook for the next 3-5 years"
  }},
  "salary_insights": {{
    "entry_level": {{
      "range": "string — e.g. $60,000 – $80,000 / year",
      "years": "0-2 years"
    }},
    "mid_level": {{
      "range": "string",
      "years": "3-5 years"
    }},
    "senior_level": {{
      "range": "string",
      "years": "6+ years"
    }},
    "user_estimate": "string — salary estimate tailored to the user's {experience} years of experience",
    "notes": "string — factors affecting salary (location, company size, etc.)"
  }},
  "top_hiring_companies": [
    {{
      "name": "string",
      "type": "Startup | Mid-size | Enterprise | FAANG",
      "notable_roles": "string — example roles they hire for"
    }}
  ],
  "booming_languages_and_tools": [
    {{
      "name": "string",
      "category": "Language | Framework | Tool | Platform | Cloud",
      "trend": "Rising | Stable | Declining",
      "why_important": "string — one sentence"
    }}
  ],
  "layoff_analysis": {{
    "recent_layoffs": "string — summary of recent layoffs in this domain (last 12 months)",
    "affected_companies": ["string"],
    "risk_level": "High | Medium | Low",
    "safe_niches": "string — sub-domains or roles less affected by layoffs"
  }},
  "skill_gaps_and_recommendations": {{
    "missing_skills": ["string"],
    "certifications": ["string"],
    "advice": "string — personalised career advice based on their profile"
  }},
  "job_titles_to_target": ["string"],
  "remote_work_availability": "High | Medium | Low",
  "interview_tips": ["string"]
}}

Be specific, accurate, and tailor all numbers/companies to the {domain} field and {location} where relevant.
"""

# ── Routes ────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    payload    = request.get_json(force=True)
    domain     = payload.get("domain", "").strip()
    experience = payload.get("experience", "").strip()
    location   = payload.get("location", "").strip()
    skills     = payload.get("skills", "").strip()

    if not domain:
        return jsonify({"error": "Domain is required."}), 400

    prompt = build_prompt(domain, experience, location, skills)

    try:
        response = model.generate_content(prompt)
        raw = response.text.strip()

        # Strip markdown fences if model still wraps them
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)

        data = json.loads(raw)
    except json.JSONDecodeError as je:
        return jsonify({"error": f"AI returned invalid JSON: {je}"}), 500
    except Exception as e:
        return jsonify({"error": f"Gemini error: {str(e)}"}), 500

    return jsonify({"success": True, "data": data})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
