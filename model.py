import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import pickle
import os

def train_model():
    # Synthetic dataset for demonstration
    data = {
        'text': [
            "The earth is flat and the moon is made of cheese.", 
            "Scientists confirm that the earth is round.",
            "Aliens have landed in New York City today.",
            "The stock market crashed properly due to economic downturn.",
            "Drinking water is essential for hydration.",
            "Government announces new tax cuts for small businesses.",
            "Celebrity reveals they are actually a robot from the future.",
            "Local team wins the championship game in overtime."
        ],
        'label': [
            'FAKE', 
            'REAL', 
            'FAKE', 
            'REAL', 
            'REAL', 
            'REAL', 
            'FAKE', 
            'REAL'
        ]
    }
    
    df = pd.DataFrame(data)
    
    # Split the dataset
    x_train, x_test, y_train, y_test = train_test_split(df['text'], df['label'], test_size=0.2, random_state=7)
    
    # Initialize a TfidfVectorizer
    tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
    
    # Fit and transform train set, transform test set
    tfidf_train = tfidf_vectorizer.fit_transform(x_train) 
    tfidf_test = tfidf_vectorizer.transform(x_test)
    
    # Initialize a PassiveAggressiveClassifier
    pac = PassiveAggressiveClassifier(max_iter=50)
    pac.fit(tfidf_train, y_train)
    
    # Predict on the test set and calculate accuracy
    y_pred = pac.predict(tfidf_test)
    score = accuracy_score(y_test, y_pred)
    print(f'Accuracy: {score*100:.2f}%')
    
    # Save the model and vectorizer
    with open('model.pkl', 'wb') as file:
        pickle.dump(pac, file)
        
    with open('vectorizer.pkl', 'wb') as file:
        pickle.dump(tfidf_vectorizer, file)
        
    print("Model and vectorizer saved successfully.")

if __name__ == '__main__':
    train_model()
