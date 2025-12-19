from sklearn.linear_model import LinearRegression
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np

def test_linear():
    print("Fetching data...")
    boston = fetch_openml(data_id=531, as_frame=True, parser='auto')
    X = boston.data
    y = boston.target
    
    selected_features = ['CRIM', 'RM', 'LSTAT']
    X = X[selected_features]
    
    print("Training Linear Regression...")
    model = LinearRegression()
    model.fit(X, y)
    
    print("\nCoefficients:")
    for name, coef in zip(selected_features, model.coef_):
        print(f"{name:<10}: {coef:.4f}")
        
    # Check monotonicity
    print("\nTesting Monotonicity (Holding RM=6, LSTAT=10 constant):")
    print("-" * 50)
    
    fixed_rooms = 6.0
    fixed_lstat = 10.0
    
    crime_values = [0.1, 1.0, 5.0, 10.0, 20.0, 50.0]
    
    for crim in crime_values:
        input_data = pd.DataFrame([{'CRIM': crim, 'RM': fixed_rooms, 'LSTAT': fixed_lstat}])
        pred = model.predict(input_data)[0]
        print(f"CRIM: {crim:<5} -> Price: ${pred*1000:,.0f}")

    if model.coef_[0] < 0:
        print("\nSUCCESS: CRIM coefficient is negative. Price strictly decreases as Crime increases.")
    else:
        print("\nFAILURE: CRIM coefficient is positive.")

if __name__ == "__main__":
    test_linear()
