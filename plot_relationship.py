import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_openml

def plot_relationship():
    print("Fetching data...")
    boston = fetch_openml(data_id=531, as_frame=True, parser='auto')
    df = boston.frame
    
    # Rename for clarity if needed, but OpenML names are standard
    # CRIM is 'CRIM', Target is 'MEDV'
    
    plt.figure(figsize=(10, 6))
    sns.set_style("whitegrid")
    
    # Plot CRIM vs MEDV
    sns.scatterplot(data=df, x='CRIM', y='MEDV', alpha=0.6, color='red')
    
    # Add trend line
    sns.regplot(data=df, x='CRIM', y='MEDV', scatter=False, color='blue')
    
    plt.title('Relationship: Crime Rate vs House Price', fontsize=16)
    plt.xlabel('Crime Rate (CRIM) - Per capita by town', fontsize=12)
    plt.ylabel('House Price (MEDV) - Median Value ($1000s)', fontsize=12)
    
    # highlight the inverse relationship
    plt.annotate('High Crime = Low Price', xy=(40, 10), xytext=(50, 20),
                 arrowprops=dict(facecolor='black', shrink=0.05))
                 
    plt.tight_layout()
    plt.savefig('crime_vs_price.png')
    print("Plot saved to crime_vs_price.png")

if __name__ == "__main__":
    plot_relationship()
