# Fake News Detection System

This project is a web-based application that detects fake news articles using Machine Learning (ML) and provides simulated real-time verification.

## 🚀 Features

*   **Machine Learning Detection**: Uses a `PassiveAggressiveClassifier` trained on news data to classify text as `REAL` or `FAKE`.
*   **Real-time Verification (Simulated)**: Attempts to cross-reference the news headline with web search results (DuckDuckGo).
    *   *Note: In environments where live search is restricted, this feature falls back to a simulation mode to demonstrate the UI.*
*   **Web Interface**: Clean and responsive user interface built with HTML, CSS, and JavaScript.
*   **API**: RESTful API endpoint (`/predict`) for programmatic access.

## 🛠️ Tech Stack

*   **Backend**: Python, Flask
*   **Machine Learning**: scikit-learn, pandas, numpy
*   **Search Integration**: duckduckgo-search
*   **Frontend**: HTML5, CSS3, JavaScript (Fetch API)

## 📦 Installation

1.  **Clone the repository** (if applicable) or download the source code.
2.  **Navigate to the project directory**:
    ```bash
    cd "Fake news detection"
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ Usage

1.  **Train the Model** (First time run):
    This generates the `model.pkl` and `vectorizer.pkl` files.
    ```bash
    python model.py
    ```

2.  **Start the Server**:
    ```bash
    python app.py
    ```
    The application will run at `http://127.0.0.1:5000`.

3.  **Test the Application**:
    *   Open your browser and go to `http://127.0.0.1:5000`.
    *   Paste a news article or headline into the text box.
    *   Click **Predict**.
    *   View the prediction (REAL/FAKE) and the verification sources.

## 📂 Project Structure

*   `app.py`: Main Flask application handling routes and logic.
*   `model.py`: Script to train and save the ML model.
*   `requirements.txt`: List of Python dependencies.
*   `templates/index.html`: Main frontend HTML file.
*   `static/style.css`: Stylesheet for the web interface.
*   `static/script.js`: Client-side logic for API communication.
*   `model.pkl` & `vectorizer.pkl`: Serialized ML model files (generated).
