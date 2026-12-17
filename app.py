
from flask import Flask, render_template, request, Response
from urllib.parse import urlparse
import joblib
import csv
import io

from database import create_table, save_scan, get_history, clear_history

app = Flask(__name__)

model = joblib.load("models/phishing_model.pkl")

# Create database table
create_table()

def extract_features(url):
    return [[
        len(url),
        url.count("."),
        url.count("-"),
        url.count("/"),
        url.count("@"),
        url.count("?"),
        url.count("="),
        sum(char.isdigit() for char in url)
    ]]

def valid_url(url):
    parsed = urlparse(url)

    return (
        parsed.scheme in ["http", "https"]
        and bool(parsed.hostname)
        and "." in parsed.hostname
    )

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    error = ""
    confidence = None

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        if not valid_url(url):
            error = "Please enter a valid website URL."

        else:
            features = extract_features(url)
            prediction = model.predict(features)[0]
            probabilities = model.predict_proba(features)[0]

            class_index = list(model.classes_).index(prediction)
            confidence = round(probabilities[class_index] * 100, 2)

            result = (
                "Phishing URL" if prediction == 1
                else "Legitimate URL"
            )

            save_scan(url, result, confidence)

    records = get_history()

    history = [
        {
            "url": row[0],
            "result": row[1],
            "confidence": round(row[2], 2)
        }
        for row in records
    ]

    return render_template(
        "index.html",
        result=result,
        error=error,
        confidence=confidence,
        history=history
    )

@app.route("/clear")
def clear():
    clear_history()
    return render_template(
        "index.html",
        result="",
        error="",
        confidence=None,
        history=[]
    )

@app.route("/download")
def download_report():
    records = get_history()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Website URL",
        "Prediction",
        "Confidence",
        "Scan Time"
    ])

    for row in records:
        writer.writerow(row)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=PhishGuard_Scan_Report.csv"
        }
    )

if __name__ == "__main__":
    app.run(debug=True)
