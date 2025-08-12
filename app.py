from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load model and feature list
model = joblib.load("credit_risk_model.pkl")
features = joblib.load("credit_features.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        values = [float(request.form[f]) for f in features]
        input_data = np.array(values).reshape(1, -1)
        prediction = model.predict(input_data)[0]
        result = "Loan Approved ✅" if prediction == 1 else "Loan Rejected ❌"
        return render_template("index.html", prediction=result)
    except Exception as e:
        return render_template("index.html", prediction=f"Error: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)
