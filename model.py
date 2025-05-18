import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib

def preprocess_data(df):
    """
    Preprocess the credit card transaction data
    """
    # Separate features and target
    X = df.drop('Class', axis=1)
    y = df['Class']
    
    # Scale the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Save the scaler for future use
    joblib.dump(scaler, 'scaler.joblib')
    
    return X_scaled, y

def train_model():
    """
    Train the fraud detection model
    """
    try:
        # Load data
        df = pd.read_csv('creditcard.csv')
        
        # Preprocess data
        X_scaled, y = preprocess_data(df)
        
        # Split the data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Initialize and train the model
        model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            class_weight='balanced'
        )
        
        model.fit(X_train, y_train)
        
        # Calculate and print model performance
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        
        print(f"Training accuracy: {train_score:.4f}")
        print(f"Testing accuracy: {test_score:.4f}")
        
        # Save the model
        joblib.dump(model, 'fraud_detection_model.joblib')
        
        return True
    
    except Exception as e:
        print(f"Error training model: {str(e)}")
        return False

if __name__ == "__main__":
    train_model()