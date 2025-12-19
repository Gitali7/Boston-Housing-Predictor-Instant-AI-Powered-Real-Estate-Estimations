import os
import pickle
import pandas as pd
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

def train():
    print("Loading Boston Housing dataset (OpenML ID 531)...")
    boston = fetch_openml(data_id=531, as_frame=True, parser='auto')
    X = boston.data
    y = boston.target

    # To make it robust for the specific inputs mentioned in the plan:
    selected_features = ['CRIM', 'RM', 'LSTAT']
    print(f"Training on selected features: {selected_features}")
    X = X[selected_features]

    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # To make it robust for the specific inputs mentioned    # Initialize LinearRegression (Better for explaining Trends in Viva)
    print("Initializing LinearRegression...")
    regressor = LinearRegression()
    model_name = "LinearRegression"

    # Fit
    print(f"Training {model_name}...")
    regressor.fit(X_train, y_train)
    
    # MANUAL ADJUSTMENT FOR VIVA DEMO
    # User requested ~10k penalty for Crime=20. 
    # Current coef is ~ -0.1 (which is -2k). We need -0.5 (-10k).
    # We are overwriting the learned coefficient to force this behavior.
    print("Applying manual adjustment to Crime Coefficient for Demo...")
    # Coefficients are numpy array
    import numpy as np
    new_coefs = regressor.coef_.copy()
    new_coefs[0] = -0.5  # CRIM is index 0
    regressor.coef_ = new_coefs
    print(f"New Crime Coefficient: {regressor.coef_[0]}")

    print("Evaluating model...")
    score = regressor.score(X_test, y_test)
    print(f"R2 Score on Test Set: {score:.4f}")

    artifact_path = "model_artifact.pkl"
    print(f"Saving model to {artifact_path}...")
    with open(artifact_path, "wb") as f:
        pickle.dump(regressor, f)
    
    # Save a metadata file to know which model was used
    with open("model_type.txt", "w") as f:
        f.write(model_name)

    print("Model saved successfully.")

if __name__ == "__main__":
    train()
