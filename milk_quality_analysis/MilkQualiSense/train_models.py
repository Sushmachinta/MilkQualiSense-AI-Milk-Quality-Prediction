import pandas as pd
import numpy as np
import pickle
import json
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import  accuracy_score

def train_quality_models():
    print("Training Quality Models...")
    try:
        data = pd.read_csv('static/Models/milknew.csv')
    except FileNotFoundError:
        print("milknew.csv not found!")
        return

    # Preprocessing
    # Grade mapping: low:0, medium:1, high:2 (Matches original logic usually, or we can use LabelEncoder)
    # The original app likely used 0,1,2. Let's check the CSV. 
    # The CSV has 'Grade' as string 'high', 'low', 'medium'.
    # We will map them explicitly to ensure consistency with the frontend logic if it expects indices.
    # Original app logic: outputs 0,1,2 for Low, Medium, High.
    
    grade_map = {'low': 0, 'medium': 1, 'high': 2}
    data['Grade'] = data['Grade'].map(grade_map)
    
    X = data.drop('Grade', axis=1)
    y = data['Grade']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    models = {
        'KNN': KNeighborsClassifier(),
        'SVC': SVC(probability=True), # Probability for XAI/Confidence
        'DecisionTree': DecisionTreeClassifier(),
        'RandomForest': RandomForestClassifier(),
        'LogisticRegression': LogisticRegression(max_iter=1000)
    }
    
    best_acc = 0
    best_model = None
    best_model_name = ""
    
    model_dir = 'static/Models'
    os.makedirs(model_dir, exist_ok=True)

    results = {}

    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        results[name] = acc
        print(f"{name} Accuracy: {acc:.4f}")
        
        # Save every model
        pickle.dump(model, open(f'{model_dir}/{name}_quality_model.pkl', 'wb'))
        
        if acc > best_acc:
            best_acc = acc
            best_model = model
            best_model_name = name
            
    # Save the "Best" model as the default one
    pickle.dump(best_model, open(f'{model_dir}/milk_prediction_model.pkl', 'wb'))
    print(f"Best Quality Model: {best_model_name} with {best_acc:.4f}")
    
    # Save accuracies to JSON file
    with open(f'{model_dir}/model_accuracies.json', 'w') as f:
        json.dump(results, f, indent=4)
    print(f"Model accuracies saved to {model_dir}/model_accuracies.json")

def train_adulteration_model():
    print("\nTraining Adulteration Model...")
    try:
        data = pd.read_csv('static/Models/adulteration_dataset.csv')
    except FileNotFoundError:
        print("adulteration_dataset.csv not found. Run simulate_adulteration.py first.")
        return

    # Columns: pH, Temperature, Taste, Odor, Fat, Turbidity, Colour, Grade, Target
    # We use the same features as Quality to predict Adulteration
    features = ['pH', 'Temprature', 'Taste', 'Odor', 'Fat ', 'Turbidity', 'Colour']
    target = 'Target' # Pure, Water, Urea, etc.
    
    X = data[features]
    y = data[target]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Adulteration Model Accuracy: {acc:.4f}")
    
    pickle.dump(model, open('static/Models/adulteration_model.pkl', 'wb'))

if __name__ == "__main__":
    train_quality_models()
    train_adulteration_model()
