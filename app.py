
from flask import Flask, render_template, request

app = Flask(__name__)

def mock_risk_score(indicator, value):
    """
    Simple mock scoring logic for demonstration purposes.
    """
    value = value.lower()

    if indicator == "ip":
        if value.startswith("192.168") or value.startswith("10."):
            return "Low", "Private/internal IP address pattern detected."
        else:
            return "Medium", "Public IP address requires further review."

    if indicator == "url":
        if "login" in value or "verify" in value:
            return "High", "URL contains common phishing keywords."
        else:
            return "Medium", "URL does not match known safe patterns."

    if indicator == "hash":
        if len(value) < 32:
            return "Low", "Hash length is unusually short."
        else:
            return "Medium", "Hash format appears valid and requires lookup."

    return "Low", "No risk indicators detected."

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        indicator = request.form.get("indicator")
        value = request.form.get("value")

        risk, explanation = mock_risk_score(indicator, value)

        result = {
            "indicator": indicator.upper(),
            "value": value,
            "risk": risk,
            "explanation": explanation
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
