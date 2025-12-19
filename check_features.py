import pickle
import pandas as pd
import numpy as np

def check_features():
    print("Loading model...")
    with open("model_artifact.pkl", "rb") as f:
        model = pickle.load(f)
    
    feature_names = ['RM', 'LSTAT', 'PTRATIO', 'CRIM']
    importances = model.feature_importances_
    
    print("\nFeature Importances:")
    print("-" * 30)
    for name, importance in zip(feature_names, importances):
        print(f"{name:<10}: {importance:.1%}")
    print("-" * 30)
    print("Explanation:")
    print("RM (Rooms) and LSTAT (Status) usually dominate the price prediction.")

if __name__ == "__main__":
    check_features()
