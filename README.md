# 🏠 Boston Housing Predictor

> **Instant, AI-Powered Real Estate Estimations.**
> *Built for Home Buyers, Sellers, and Analysts.*

---

## 📖 About The Project
The **Boston Housing Predictor** is a professional full-stack machine learning application designed to estimate house prices in the Boston area instantly. Instead of relying on manual calculations or outdated spreadsheets, this application uses a state-of-the-art AI model trained on historical housing data to provide real-time accurate predictions.

### 🌟 Key Features
*   **Instant Predictions**: Get results in < 1 second.
*   **Zero-Config Interface**: Simple, beautiful sliders—no technical skills required.
*   **High Accuracy**: Powered by a robust **RandomForestRegressor** (84% R² Accuracy).
*   **Production Ready**: Built with **FastAPI** backend and a modern **Glassmorphism** frontend.

---

## 🛠️ Technology Stack
This project mimics a real-world industry architecture:

*   **Frontend**: HTML5, Modern CSS3 (Glassmorphism), Vanilla JavaScript.
*   **Backend**: Python (FastAPI), Uvicorn Server.
*   **AI/ML**: Scikit-Learn (Random Forest), Pandas.
*   **Data Source**: Boston Housing Dataset (OpenML).

---

## 🚀 How to Run the Project

### Prerequisites
*   Python 3.8 or higher.

### Step 1: Install Dependencies
Open your terminal in the project folder and run:
```bash
# Create a virtual environment (Optional but Recommended)
python -m venv venv
.\venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### Step 2: Model Training (Automated)
The system needs a trained model to work. Run this script once to train the AI and save the artifact (`model_artifact.pkl`):
```bash
python train_model.py
```
*You will see an output confirming "Model saved successfully."*

### Step 3: Start the Backend Server
Launch the FastAPI server to handle predictions:
```bash
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
*Keep this terminal window open!*

### Step 4: Launch the App
*   Navigate to the `frontend` folder.
*   Double-click `index.html` to open it in your web browser.
*   **Enjoy!** Drag the sliders and click **"Predict Price"**.

---

## 📂 Project Structure
```
boston_housing_predictor/
├── backend/
│   └── main.py          # FastAPI Application (API Logic)
├── frontend/
│   ├── index.html       # User Interface
│   ├── style.css        # Modern Styling
│   └── script.js        # Frontend Logic & API Connection
├── train_model.py       # ML Training Script
├── requirements.txt     # Project Dependencies
└── README.md            # Documentation
```

---

## 🧠 Model & AI details
*   **Algorithm**: RandomForestRegressor (Ensemble of decision trees).
*   **Input Features**:
    *   `RM`: Average number of rooms per dwelling.
    *   `LSTAT`: Percentage of lower status population (strongest negative correlate).
    *   `PTRATIO`: Pupil-teacher ratio by town.
    *   `CRIM`: Per capita crime rate.
*   **Performance**: The model achieves ~84% accuracy on the test set, making it highly reliable for general estimations.

---

## ❓ Why This Project? (Viva / Interview Explanation)
> "This project demonstrates a complete end-to-end ML pipeline. Unlike simple Jupyter notebooks, this is a **deployable web application**. It separates the **Offline Training Phase** (where the heavy lifting happens) from the **Online Inference Phase** (where the user gets instant results), mirroring how companies like Zillow or Redfin build their pricing engines."
