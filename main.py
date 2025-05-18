from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import pandas as pd
from model import train_model, preprocess_data
import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

# Configure OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="API for detecting fraudulent credit card transactions",
    version="1.0.0"
)

class Transaction(BaseModel):
    amount: float
    v1: float
    v2: float
    v3: float
    v4: float
    v5: float
    v6: float
    v7: float
    v8: float
    v9: float
    v10: float
    v11: float
    v12: float
    v13: float
    v14: float
    v15: float
    v16: float
    v17: float
    v18: float
    v19: float
    v20: float
    v21: float
    v22: float
    v23: float
    v24: float
    v25: float
    v26: float
    v27: float
    v28: float
    id: float = 0.0  # Adding ID field with default value of 0.0

@app.get("/")
async def root():
    return {"message": "Credit Card Fraud Detection API"}

@app.post("/predict")
async def predict_fraud(transaction: Transaction):
    try:
        # Convert input to array format
        features = np.array([[
            transaction.v1, transaction.v2, transaction.v3, transaction.v4,
            transaction.v5, transaction.v6, transaction.v7, transaction.v8,
            transaction.v9, transaction.v10, transaction.v11, transaction.v12,
            transaction.v13, transaction.v14, transaction.v15, transaction.v16,
            transaction.v17, transaction.v18, transaction.v19, transaction.v20,
            transaction.v21, transaction.v22, transaction.v23, transaction.v24,
            transaction.v25, transaction.v26, transaction.v27, transaction.v28,
            transaction.amount, transaction.id
        ]])
        
        # Load the model
        model = joblib.load('fraud_detection_model.joblib')
        
        # Make prediction
        prediction = model.predict(features)[0]
        
        # Get probability scores if available (for RandomForest)
        try:
            probabilities = model.predict_proba(features)[0]
            confidence = max(probabilities) * 100
        except:
            confidence = 95.0  # Default if probabilities not available
        
        # Generate AI-powered analysis for all transactions
        ai_analysis = None
        try:
            # Use OpenAI to analyze the transaction
            transaction_data = {
                "amount": float(transaction.amount),
                "features": {f"v{i+1}": float(features[0][i]) for i in range(28)}
            }
            
            # Determine the prompt based on the prediction
            if bool(prediction) or probabilities[1] > 0.2:
                prompt = f"Analyze this transaction and explain why it might be fraudulent or suspicious. Transaction data: {transaction_data}"
            else:
                prompt = f"This transaction was classified as legitimate with {round(confidence, 2)}% confidence. Analyze the transaction data and explain why it appears to be a normal transaction: {transaction_data}"
            
            response = openai.chat.completions.create(
                model="gpt-4",  # Changed from gpt-4o to gpt-4
                messages=[
                    {"role": "system", "content": "You are a fraud detection expert analyzing credit card transactions."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300
            )
            ai_analysis = response.choices[0].message.content
        except Exception as ai_error:
            ai_analysis = f"AI analysis unavailable: {str(ai_error)}"
        
        return {
            "fraud_detected": bool(prediction),
            "prediction_value": int(prediction),
            "transaction_amount": transaction.amount,
            "confidence": round(confidence, 2),
            "ai_analysis": ai_analysis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)