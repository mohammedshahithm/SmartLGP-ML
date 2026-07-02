import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
df=pd.read_csv("data/lpg_dataset.csv")
X=df[[
    "Family_Size",
    "Weight",
    "Gas_Remaining",
    "Daily_Usage",
    "Temperature",
    "MQ2"
]]
y=df["Remaining_Days"]
X_train,X_test,y_train,y_test=train_test_split(
  X,
  y,
  test_size=0.2,
  random_state=42
)
print("Training Samples :", len(X_train))
print("Testing Samples :", len(X_test))
model=RandomForestRegressor(
  n_estimators=100,
  random_state=42
)
model.fit(X_train,y_train)
predictions=model.predict(X_test)
print("\nFirst 10 Predictions:")
print(predictions[:20]
)
comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": predictions
})
print("\nComparison")
print(comparison.head(20))
mae=mean_absolute_error(y_test,predictions)
mse=mean_squared_error(y_test,predictions)
r2=r2_score(y_test,predictions)
print("\nModel Evaluation")
print("MAE:",mae)
print("MSE:",mse)
print("R²_score:",r2)