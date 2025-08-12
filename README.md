# Credit Risk Prediction Using Flask & Decision Tree

A Flask web app that predicts whether a loan applicant is at risk or not based on selected financial and personal details using a Decision Tree model.

---

## Overview

This project processes a credit dataset, selects only the most relevant features, and trains a Decision Tree classifier to predict loan risk. The trained model is integrated into a Flask web app that allows users to input applicant details and receive predictions instantly.

---

## Features

- Minimal, HTML-based web UI (no CSS styling) for input and output.
- Decision Tree classifier built using scikit-learn.
- Uses only necessary columns from the dataset for faster and cleaner predictions.
- Simple, lightweight design for easy deployment.

---

## Project Structure

```
Credit_Risk_Prediction/
│
├── app.py
├── credit_data.csv (or dataset file)
├── model.pkl
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

---

## Setup & Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/AbikshaaDevi/Credit_Risk_Prediction.git
   cd Credit_Risk_Prediction
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask app**
   ```bash
   python app.py
   ```

4. **Access the app**
   Open your browser and go to: `http://127.0.0.1:5000/`

5. **Make a prediction**
   Fill in the required fields and click the predict button. The app will display whether the applicant is **High Risk** or **Low Risk**.

---

## Deployment

You can deploy this application to:
- **Render**
- **Heroku**
- Any hosting service that supports Python & Flask

---

## About the Author

Developed by **Abikshaa Devi** to demonstrate combining machine learning with a simple Flask web interface for a real-world finance problem.

---

## Contributions

Feel free to:
- Improve model accuracy by testing other algorithms (e.g., Random Forest, Gradient Boosting).
- Add CSS for better styling.
- Expand dataset and features for more robust predictions.
