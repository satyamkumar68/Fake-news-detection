from flask import Flask, render_template, request, jsonify
import pickle
from duckduckgo_search import DDGS

app = Flask(__name__)

# Load model and vectorizer
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)
with open('vectorizer.pkl', 'rb') as file:
    vectorizer = pickle.load(file)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
            
        # ML Prediction
        tfidf_text = vectorizer.transform([text])
        prediction = model.predict(tfidf_text)
        ml_result = prediction[0]
        
        # Real-time Verification (DuckDuckGo Search)
        search_query = text[:60]
        search_results = []
        
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(search_query, max_results=3))
                for result in results:
                    search_results.append({
                        'title': result.get('title'),
                        'url': result.get('href'),
                        'description': result.get('body')
                    })
        except Exception as e:
            print(f"Search error: {e}")
            
        # Fallback for demonstration if search is blocked/empty
        if not search_results:
            search_results = [
                {
                    'title': 'SIMULATION: Verified Source (Search Blocked)',
                    'url': '#',
                    'description': 'Live search is restricted in this environment. This is a placeholder to demonstrate the UI.'
                }
            ]
            if ml_result == 'REAL':
                 search_results.append({
                    'title': 'SIMULATION: Major News Outlet Report',
                    'url': '#',
                    'description': 'This story appears in multiple verified sources.'
                 })

        return jsonify({
            'prediction': ml_result,
            'search_results': search_results
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
