# 🏠 House Price Prediction ML Project

🌐 **Live Application:**  
https://house-price-prediction-ml-neaendewmj7jlbffboau4a.streamlit.app/

**Development Period:** April 2026 – May 2026

**Project Focus:** End-to-end regression modeling, feature engineering, model evaluation, Streamlit application development, FastAPI integration, and Docker-based deployment.

---


## 📌 Project Overview

This project predicts residential house prices using Machine Learning techniques on the Ames Housing Dataset.

The project demonstrates a complete end-to-end Machine Learning workflow including:

- Data Cleaning
- Missing Value Imputation
- Feature Engineering
- One-Hot Encoding
- Scaling & Outlier Handling
- Model Training & Evaluation
- Cross Validation
- Hyperparameter Tuning
- Streamlit Web App Deployment
- FastAPI Backend Development
- Docker Containerization
- GitHub Version Control

---

# 🚀 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning |
| Matplotlib & Seaborn | Data Visualization |
| Streamlit | Frontend Web Application |
| FastAPI | Backend API Framework |
| Docker | Containerization |
| Git & GitHub | Version Control |

---

# 📂 Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── api.py
├── Dockerfile
├── requirements.txt
├── README.md
├── best_house_price_model.pkl
├── scaler.pkl
├── model_columns.pkl
├── Project on_House Prices - Advanced Regression Techniques.ipynb
└── house_price_submission.csv


🤖 Machine Learning Models Used
Linear Regression
Decision Tree Regressor
Random Forest Regressor
Gradient Boosting Regressor

📊 Feature Engineering

Custom engineered features:

TotalLivingArea
AgeAtSale

Target variable transformation:

SalePrice
l
	​

og=log(1+SalePrice)

Inverse transformation:

SalePrice=e
y
−1

🏆 Final Best Model
✅ Linear Regression

The Linear Regression model achieved the best overall performance after:

Log Transformation
Scaling
Outlier Handling
Feature Engineering
Evaluation Metrics
Metric	Score
RMSE	~26619
R² Score	~0.90
MAE	~15787

🌐 Streamlit Web App

Interactive web application for predicting house prices.

▶ Run Streamlit App
streamlit run app.py

⚡ FastAPI Backend

This project also includes a production-ready FastAPI backend for serving machine learning predictions through REST APIs.

▶ Run FastAPI Server
uvicorn api:app --reload
🌍 FastAPI Local URL
http://127.0.0.1:8000
📄 Swagger API Documentation
http://127.0.0.1:8000/docs

🧪 Sample Prediction Request
{
  "area": 7420,
  "bedrooms": 4,
  "bathrooms": 2,
  "stories": 3,
  "mainroad": "yes",
  "guestroom": "no",
  "basement": "no",
  "hotwaterheating": "no",
  "airconditioning": "yes",
  "parking": 2,
  "prefarea": "yes",
  "furnishingstatus": "furnished"
}
🐳 Docker Deployment
▶ Build Docker Image
docker build -t house-price-app .
▶ Run Docker Container
For Streamlit
docker run -p 8501:8501 house-price-app
For FastAPI
docker run -p 8000:8000 house-price-app

📦 Installation
Clone Repository
git clone https://github.com/SudarshanPardeshi/house-price-prediction-ml.git
Install Dependencies
pip install -r requirements.txt

📈 Kaggle Competition

Dataset:
Ames Housing Dataset — Advanced Regression Techniques

🔥 Project Highlights
End-to-End Machine Learning Pipeline
Streamlit Frontend Deployment
FastAPI Backend API
Docker Containerization
REST API Integration
Feature Engineering
Hyperparameter Tuning
Production-Ready ML Workflow

👨‍💻 Author
Sudarshan Pardeshi
Data Analytics & Machine Learning Enthusiast

