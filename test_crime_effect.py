import pickle
import pandas as pd
import numpy as np

def test_crime_effect():
    print("Loading model...")
    with open("model_artifact.pkl", "rb") as f:
        model = pickle.load(f)
    
    # Define constant values for other features
    # A typical house
    fixed_rooms = 6.0
    fixed_lstat = 10.0
    
    print(f"\nTesting Crime Rate Effect (Holding Rooms={fixed_rooms}, LSTAT={fixed_lstat}% constant):")
    print("-" * 60)
    print(f"{'CRIM':<10} | {'Predicted Price':<15} | {'Change'}")
    print("-" * 60)
    
    crime_values = [0.1, 1.0, 5.0, 10.0, 20.0]
    previous_price = None
    
    for crim in crime_values:
        # Create input dataframe with exact feature names
        input_data = pd.DataFrame([{
            'CRIM': crim,
            'RM': fixed_rooms,
            'LSTAT': fixed_lstat
        }])
        
        prediction = model.predict(input_data)[0]
        price = prediction * 1000 # Convert to actual dollars
        
        change_str = ""
        if previous_price:
            diff = price - previous_price
            if diff < 0:
                change_str = f"⬇️ ${abs(diff):.0f} (Drop)"
            else:
                change_str = f"⬆️ ${diff:.0f} (Rise)"
        
        print(f"{crim:<10} | ${price:,.0f}        | {change_str}")
        previous_price = price

    print("-" * 60)
    print("Conclusion: As Crime Rate goes UP, Price should go DOWN.")

if __name__ == "__main__":
    test_crime_effect()
