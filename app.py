import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from flask import Flask, jsonify, render_template, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = Flask(
    __name__,
    template_folder=str(BASE_DIR),
    static_folder=str(STATIC_DIR),
)

CONFIG = {
    "name": "Vibhav",
    "brand_name": "My Portfolio",
    "email": "srijagathvibhav@gmail.com",
    "phone": "+918072058677",  # add your number here, e.g. "+91 98765 43210". The phone icon stays hidden while this is empty.
    "linkedin": " https://www.linkedin.com/in/sri-jagath-vibhav-s-32580823a",
    "github": "https://github.com/SriJagathVibhavS",
    "resume": "static/QA & Technical Engineer Resume.pdf",
}

SECTIONS = [
    {
        "key": "projects-skills",
        "code": "PS",
        "title": "Projects & Skills",
        "desc": "IoT intrusion detection, AI support bot, Python, Linux & AWS.",
        "action": "Open section",
        "img": "",
    },
    {
        "key": "resume",
        "code": "RS",
        "title": "Resume",
        "desc": "Cloud & DevOps fresher · Internships & AAA QA experience.",
        "action": "View resume",
        "img": "",
    },
    {
        "key": "hobby",
        "code": "HB",
        "title": "Hobby",
        "desc": "Gaming library, roads & screens, and terminal tinkering.",
        "action": "Explore hobby",
        "img": "",
    },
]

RESUME_LEADS_FILE = BASE_DIR / "resume_leads.jsonl"


def get_chennai_time() -> str:
    now_ist = datetime.now(ZoneInfo("Asia/Kolkata"))
    return now_ist.strftime("%I:%M %p IST").lstrip("0")


@app.route("/")
def index():
    payload = json.dumps({"config": CONFIG, "sections": SECTIONS})
    return render_template(
        "index.html",
        config=CONFIG,
        chennai_time=get_chennai_time(),
        portfolio_json=payload,
    )


@app.route("/static/<path:filename>")
def static_files(filename: str):
    return send_from_directory(str(STATIC_DIR), filename)


@app.route("/api/clock")
def api_clock():
    return jsonify({"time": get_chennai_time()})


@app.route("/api/resume-download", methods=["POST"])
def api_resume_download():
    data = request.get_json(silent=True) or {}
    if data.get("hp"):
        return jsonify({"ok": True}), 200

    record = {
        "timestamp": datetime.now(ZoneInfo("Asia/Kolkata")).isoformat(),
        "name": str(data.get("name", "")).strip(),
        "company": str(data.get("company", "")).strip(),
        "email": str(data.get("email", "")).strip(),
        "phone": str(data.get("phone", "")).strip(),
        "message": str(data.get("message", "")).strip(),
        "consent": bool(data.get("consent")),
    }
    with RESUME_LEADS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    return jsonify({"ok": True})


if __name__ == "__main__":
    STATIC_DIR.mkdir(exist_ok=True)
    app.run(host="127.0.0.1", port=5000, debug=True)