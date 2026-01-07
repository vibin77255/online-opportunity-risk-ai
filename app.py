from flask import Flask, render_template, request

app = Flask(__name__)

def analyze_text(text):
    text = text.lower()

    risk_score = 0
    reasons = []

    if "registration fee" in text or "pay" in text or "payment" in text:
        risk_score += 2
        reasons.append("Asks for money upfront")

    if "whatsapp" in text or "telegram" in text:
        risk_score += 1
        reasons.append("Uses unofficial communication")

    if "guarantee" in text or "100%" in text:
        risk_score += 2
        reasons.append("Unrealistic guarantees")

    if "earn" in text and "per day" in text:
        risk_score += 1
        reasons.append("Unrealistic daily income promise")

    if risk_score >= 4:
        return "❌ High Risk Opportunity", reasons
    elif risk_score >= 2:
        return "⚠️ Medium Risk Opportunity", reasons
    else:
        return "✅ Likely Safe Opportunity", ["No major red flags found"]

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    reasons = []

    if request.method == "POST":
        title = request.form.get("title", "")
        description = request.form.get("description", "")
        combined_text = title + " " + description

        result, reasons = analyze_text(combined_text)

    return render_template("index.html", result=result, reasons=reasons)

from flask import Flask, render_template, request

app = Flask(__name__)

def analyze_text(text):
    text = text.lower()

    risk_score = 0
    reasons = []

    if "registration fee" in text or "pay" in text or "payment" in text:
        risk_score += 2
        reasons.append("Asks for money upfront")

    if "whatsapp" in text or "telegram" in text:
        risk_score += 1
        reasons.append("Uses unofficial communication")

    if "guarantee" in text or "100%" in text:
        risk_score += 2
        reasons.append("Unrealistic guarantees")

    if "earn" in text and "per day" in text:
        risk_score += 1
        reasons.append("Unrealistic daily income promise")

    if risk_score >= 4:
        return "❌ High Risk Opportunity", reasons
    elif risk_score >= 2:
        return "⚠️ Medium Risk Opportunity", reasons
    else:
        return "✅ Likely Safe Opportunity", ["No major red flags found"]

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    reasons = []

    if request.method == "POST":
        title = request.form.get("title", "")
        description = request.form.get("description", "")
        combined_text = title + " " + description

        result, reasons = analyze_text(combined_text)

    return render_template("index.html", result=result, reasons=reasons)

if __name__ == "__main__":
    app.run()


