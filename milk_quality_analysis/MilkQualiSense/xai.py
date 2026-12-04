import pandas as pd
import numpy as np
import pickle
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import base64
from io import BytesIO

class XAIExplainer:
    def __init__(self, model_path='MilkQualiSense/static/Models/milk_prediction_model.pkl', data_path='MilkQualiSense/static/Models/milknew.csv'):
        try:
            self.model = pickle.load(open(model_path, 'rb'))
        except FileNotFoundError:
            self.model = None
            print(f"Model not found at {model_path}")

    def explain(self, input_data_dict):
        """
        Generates a Feature Importance plot.
        Fallback for SHAP if it fails.
        """
        if not self.model:
            return None
            
        try:
            # Feature names - must match training
            feature_order = ['pH', 'Temprature', 'Taste', 'Odor', 'Fat ', 'Turbidity', 'Colour']
            
            # Get feature importances if available
            if hasattr(self.model, 'feature_importances_'):
                importances = self.model.feature_importances_
            else:
                # Fallback for models without feature_importances (e.g. KNN, SVM with RBF)
                # We can't easily explain them without SHAP.
                # Return None or a generic message image?
                # Let's return None for now, app will handle it.
                return None
            
            # Create a summary bar plot
            plt.figure(figsize=(10, 5))
            
            # Sort by importance
            indices = np.argsort(importances)
            
            y_pos = np.arange(len(feature_order))
            
            # Create horizontal bar plot
            plt.barh(y_pos, importances[indices], color='skyblue')
            plt.yticks(y_pos, np.array(feature_order)[indices])
            plt.xlabel("Global Feature Importance (Model Contribution)")
            plt.title("Key Factors Influencing Prediction")
            
            # Save to buffer
            buf = BytesIO()
            plt.savefig(buf, format="png", bbox_inches='tight')
            plt.close()
            
            data = base64.b64encode(buf.getbuffer()).decode("ascii")
            return f"data:image/png;base64,{data}"
            
        except Exception as e:
            print(f"Error in explain(): {e}")
            return None
