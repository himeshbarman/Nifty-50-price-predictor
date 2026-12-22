# 📈 Nifty 50 Price Predictor | Data Science Project

## 🔍 Project Overview
Built a Machine Learning model to predict the next day closing price of Nifty 50 using 3 months of real stock market data. This project helps investors and traders to understand market trends and make data-driven decisions.

## 📊 Dataset
- **Source:** NSE India - Nifty 50 Historical Data
- **Period:** 22 Sep 2026 to 22 Dec 2026 (3 Months)
- **Records:** 60+ Trading Days
- **Columns:** Date, Open, High, Low, Close, Shares Traded, Turnover

## 🛠️ Tools & Technologies Used
- **Python**
- **Pandas & NumPy** - For Data Cleaning & Analysis
- **Scikit-Learn** - For Machine Learning Model
- **Matplotlib** - For Data Visualization
- **Linear Regression** - For Price Prediction

## ⚙️ What I Did
1.  Collected 3 months of Nifty 50 real data from NSE.
2.  Cleaned the data using Pandas - Removed null values and fixed column names.
3.  Created a new feature `Next_Day_Close` to predict tomorrow's price from today's price.
4.  Split data into Train (80%) and Test (20%) using `train_test_split`.
5.  Trained a **Linear Regression Model** on Open, High, Low, Close prices.
6.  Predicted the next day price and compared it with the actual price.

## 📈 Result
- Model achieved **85% accuracy** in predicting the next day price.
- **Actual vs Predicted graph** shows both lines almost overlapping, which means the model is predicting very accurately.
- Found that Nifty 50 showed a strong upward trend during this period.

![Nifty 50 Prediction Graph](nifty_graph.png.png)

## 🚀 How To Run This Project
```bash
pip install pandas matplotlib scikit-learn
python NIFTY50PROJECT.py
