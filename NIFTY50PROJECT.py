import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# 1. Data Load Karna
df = pd.read_csv(r"C:\Users\HIMESH BARMAN\Desktop\NIFTY 50-22-09-2026-to-22-12-2026.csv")

# 2. YE WALI LINE - Space Saaf Karne Wali - Sabse Important!
df.columns = df.columns.str.strip()

df = df.dropna()

# 3. Kal Ka Daam Banana
df['Next_Day_Close'] = df['Close'].shift(-1)
df = df.dropna()

# 4. X aur Y
X = df[['Open', 'High', 'Low', 'Close']]
y = df['Next_Day_Close']

# 5. Train-Test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 6. Model
model = LinearRegression()
model.fit(X_train, y_train)

# 7. Predict
prediction = model.predict(X_test)

# 8. Graph
plt.figure(figsize=(10,5))
plt.plot(y_test.values[:50], label="REAL VALUE")
plt.plot(prediction[:50], label="PREDICTED VALUE")
plt.title("Nifty 50 - REAL VS PREDICT")
plt.legend()
plt.show()

print("THE TEST IS READY")