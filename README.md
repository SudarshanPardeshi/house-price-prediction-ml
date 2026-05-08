\# 🏠 House Price Prediction ML Project



\## 📌 Project Overview



This project predicts residential house prices using Machine Learning techniques on the Ames Housing Dataset.



The project demonstrates a complete end-to-end Machine Learning workflow including:



\* Data Cleaning

\* Missing Value Imputation

\* Feature Engineering

\* One-Hot Encoding

\* Scaling \& Outlier Handling

\* Model Training \& Evaluation

\* Cross Validation

\* Hyperparameter Tuning

\* Streamlit Web App Deployment

\* Docker Containerization

\* GitHub Version Control



\---



\## 🚀 Technologies Used



| Technology           | Purpose              |

| -------------------- | -------------------- |

| Python               | Programming Language |

| Pandas               | Data Processing      |

| NumPy                | Numerical Operations |

| Scikit-learn         | Machine Learning     |

| Matplotlib \& Seaborn | Data Visualization   |

| Streamlit            | Web Application      |

| Docker               | Containerization     |

| Git \& GitHub         | Version Control      |



\---



\## 📂 Project Structure



```text

House-Price-Prediction/

│

├── app.py

├── Dockerfile

├── requirements.txt

├── README.md

├── best\_house\_price\_model.pkl

├── scaler.pkl

├── model\_columns.pkl

├── Project on\_House Prices - Advanced Regression Techniques.ipynb

└── house\_price\_submission.csv

```



\---



\## 🤖 Machine Learning Models Used



\* Linear Regression

\* Decision Tree Regressor

\* Random Forest Regressor

\* Gradient Boosting Regressor



\---



\## 📊 Feature Engineering



Custom engineered features:



\* `TotalLivingArea`

\* `AgeAtSale`



Target variable transformation:



```math

SalePrice\_log = log(1 + SalePrice)

```



Inverse transformation:



```math

SalePrice = e^y - 1

```



\---



\## 🏆 Final Best Model



\### ✅ Linear Regression



The Linear Regression model achieved the best overall performance after:



\* Log Transformation

\* Scaling

\* Outlier Handling

\* Feature Engineering



Evaluation Metrics:



| Metric   | Score  |

| -------- | ------ |

| RMSE     | \~26619 |

| R² Score | \~0.90  |

| MAE      | \~15787 |



\---



\## 🌐 Streamlit Web App



Interactive web application for predicting house prices.



\### Run Locally



```bash

streamlit run app.py

```



\---



\## 🐳 Docker Deployment



\### Build Docker Image



```bash

docker build -t house-price-app .

```



\### Run Docker Container



```bash

docker run -p 8501:8501 house-price-app

```



\---



\## 📦 Installation



Clone repository:



```bash

git clone https://github.com/SudarshanPardeshi/house-price-prediction-ml.git

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\---



\## 📈 Kaggle Competition



Dataset:

Ames Housing Dataset — Advanced Regression Techniques



\---



\## 👨‍💻 Author



\# Sudarshan Pardeshi



\### Data Analytics \& Machine Learning Enthusiast



GitHub:

https://github.com/SudarshanPardeshi



