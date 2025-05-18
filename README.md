# Credit Card Fraud Detection System

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/FastAPI-0.95.0-green" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Docker-Latest-blue" alt="Docker"/>
  <img src="https://img.shields.io/badge/AI-Powered-purple" alt="AI Powered"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License"/>
</div>

<br>

A machine learning-powered API system for detecting fraudulent credit card transactions in real-time. This project utilizes FastAPI to serve a RandomForest classification model with advanced AI-driven analysis, packaged in Docker for easy deployment and scalability.

## Table of Contents

- [Features](#features)
- [System Architecture](#system-architecture)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [API Usage](#api-usage)
  - [Endpoints](#endpoints)
  - [Request & Response Format](#request--response-format)
- [AI-Powered Analysis](#ai-powered-analysis)
- [Docker Deployment](#docker-deployment)
- [Model Information](#model-information)
- [Development Guide](#development-guide)
- [License](#license)

## Features

✅ **AI-Powered Analysis**: Advanced transaction analysis using OpenAI with natural language explanations  
✅ **Real-Time Detection**: Immediate fraud detection with confidence scores  
✅ **Machine Learning Core**: RandomForest classifier trained on historical transaction patterns  
✅ **Dockerized Deployment**: Containerized services for seamless deployment  
✅ **RESTful API**: Clean, documented endpoints with FastAPI and Swagger  
✅ **Data Privacy**: Works with anonymized PCA-transformed transaction data

## System Architecture

The system consists of two main components:

1. **Model Training Service**: 
   - Processes historical transaction data
   - Trains the RandomForest classifier
   - Performs feature preprocessing and scaling
   - Saves the trained model for use by the API

2. **API Service**:
   - Serves the trained model via a REST API
   - Processes transactions in real-time
   - Provides fraud predictions with confidence scores
   - Delivers AI-powered analysis explaining the predictions

## Quick Start

The fastest way to get the system running is with Docker:

```bash
# Clone the repository
git clone https://github.com/mrchandrayee/AI-Powered-Credit-Card-Fraud-Detection.git
cd credit-card-fraud-detection

# Copy the example environment file and configure your OpenAI API key
cp .env.example .env
# Edit .env to add your OpenAI API key

# Build and start the services
docker-compose up --build
```

The API will be available at http://localhost:8000 with Swagger documentation at http://localhost:8000/docs

## Installation

### Prerequisites

- Python 3.8+
- Docker and Docker Compose (recommended)
- OpenAI API key

### Local Setup

1. Clone this repository
2. Create and configure the .env file with your OpenAI API key
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the model training:
   ```bash
   python model.py
   ```
5. Run the API locally:
   ```bash
   python main.py
   ```

## API Usage

### Endpoints

| Endpoint    | Method | Description                            |
|-------------|--------|----------------------------------------|
| `/`         | GET    | Health check and API information       |
| `/predict`  | POST   | Submit transaction data for prediction |
| `/docs`     | GET    | OpenAPI documentation (Swagger UI)     |

### Request & Response Format

#### Fraud Detection Request

```json
{
  "amount": 100.0,
  "v1": -1.359807,
  "v2": -0.072781,
  "v3": 2.536347,
  "v4": 1.378155,
  "v5": -0.338321,
  "v6": 0.462388,
  "v7": 0.239599,
  "v8": 0.098698,
  "v9": 0.363787,
  "v10": 0.090794,
  "v11": -0.551600,
  "v12": -0.617801,
  "v13": -0.991390,
  "v14": -0.311169,
  "v15": 1.468177,
  "v16": -0.470401,
  "v17": 0.207971,
  "v18": 0.025791,
  "v19": 0.403993,
  "v20": 0.251412,
  "v21": -0.018307,
  "v22": 0.277838,
  "v23": -0.110474,
  "v24": 0.066928,
  "v25": 0.128539,
  "v26": -0.189115,
  "v27": 0.133558,
  "v28": -0.021053,
  "id": 0.0
}
```

#### Fraud Detection Response

```json
{
  "fraud_detected": false,
  "prediction_value": 0,
  "transaction_amount": 100.0,
  "confidence": 99.58,
  "ai_analysis": "The model predicts a transaction to be legitimate or a fraud based on various anonymized features V1 to V28. These features are the result of a Principal Component Analysis (PCA) transformation which is done for security and privacy reasons. Although the specifics about each feature are unknown due to anonymization, typically the model learns from patterns related to transaction amounts, frequency, geographic location, time, previous fraud reports, etc. In this specific transaction, it seems that the amount of $100.0 aligns with the average transactions made by the card holder. None of the negative feature values are extremely low and none of the positive feature values are extremely high, which is a good sign, as overly high or low values may indicate anomalies. More importantly, the model's confidence score of classifying the transaction as legitimate is extremely high (99.58%)."
}
```

Where:
- `fraud_detected`: Boolean indicating whether the transaction is predicted as fraudulent
- `prediction_value`: Raw prediction value (0 for legitimate, 1 for fraudulent)
- `transaction_amount`: Echo of the submitted transaction amount
- `confidence`: The model's confidence percentage in its prediction
- `ai_analysis`: An AI-generated human-readable explanation of the prediction

## AI-Powered Analysis

The system combines machine learning with natural language AI to provide comprehensive transaction analysis:

1. The RandomForest model first makes a prediction based on statistical patterns
2. The confidence score quantifies the model's certainty in the prediction
3. For all transactions, the system generates a detailed AI analysis:
   - For legitimate transactions: explains why the transaction appears normal
   - For suspicious transactions: explains potential fraud indicators
   - Provides context about the transaction features that influenced the decision

This combination delivers both accurate predictions and explainable AI, making the system more trustworthy and actionable for fraud prevention teams.

## Docker Deployment

The project is containerized for easy deployment. The Docker setup includes:

### Docker Compose Structure
```yaml
version: '3.8'

services:
  model_training:
    build:
      context: .
      dockerfile: Dockerfile
    volumes:
      - .:/app
    command: python model.py
    deploy:
      resources:
        limits:
          memory: 4G
    environment:
      - PYTHONDONTWRITEBYTECODE=1

  api:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    volumes:
      - .:/app
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload
    depends_on:
      - model_training
```

### Running with Docker

1. Start all services simultaneously:
   ```bash
   docker-compose up
   ```

2. Recommended approach - Start services sequentially:
   
   First, build and run the model training:
   ```bash
   docker-compose up model_training
   ```

   Then start the API server:
   ```bash
   docker-compose up api
   ```

   The API will be available at http://localhost:8000 with these endpoints:
   - GET / - Basic health check
   - POST /predict - Submit transaction data for fraud detection
   - GET /docs - Interactive API documentation

3. Start only the API service (assuming model is already trained):
   ```bash
   docker-compose up api
   ```

4. Rebuild containers after changes:
   ```bash
   docker-compose up --build
   ```

## Model Information

The fraud detection model:

- **Algorithm**: RandomForest Classifier
- **Features**: 30 features (V1-V28 anonymized features, transaction amount, and ID)
- **Training Data**: Historical credit card transaction data
- **Feature Preprocessing**: Standard scaling (saved in `scaler.joblib`)
- **Model Storage**: Serialized using joblib (`fraud_detection_model.joblib`)

### AI-Powered Fraud Prevention

This system is designed with advanced AI capabilities for fraud prevention:

1. **Machine Learning Core**: Uses a RandomForest classifier trained on historical transaction patterns
2. **Pattern Recognition**: Identifies unusual transaction behaviors that may indicate fraud
3. **Real-time Analysis**: Processes transactions instantly to prevent fraudulent activities
4. **OpenAI Integration**: Configured with OpenAI API access for enhanced analytics capabilities
   - API key stored securely in `.env` file
   - Can be used for additional text analysis or advanced pattern detection

The system can be extended with:
- Anomaly detection algorithms
- Deep learning models for more complex pattern recognition
- User behavior analysis
- Integration with external fraud databases

### Dataset Structure
The model is trained on credit card transaction data with the following structure:

- **id**: Unique identifier for each transaction
- **V1-V28**: Anonymized features representing various transaction attributes (e.g., time, location, etc.) resulting from PCA transformation
- **amount**: The transaction amount
- **Class**: Binary label indicating whether the transaction is fraudulent (1) or not (0)

### Feature Description
- `V1-V28`: Anonymized features resulting from PCA transformation
- `amount`: Transaction amount
- `id`: Transaction identifier (optional, defaults to 0.0)

## Development Guide

### Project Structure
```
├── creditcard.csv          # Training dataset
├── docker-compose.yml      # Docker configuration
├── Dockerfile              # Docker image definition
├── fraud_detection_model.joblib  # Trained model
├── main.py                 # FastAPI application
├── model.py                # Model training code
├── requirements.txt        # Python dependencies
├── scaler.joblib           # Feature scaler
├── .env                    # Environment variables (API keys)
└── README.md               # Project documentation
```

### Environment Variables

The project uses the following environment variables stored in the `.env` file:

- `OPENAI_API_KEY`: API key for accessing OpenAI services (used for advanced fraud detection analytics)

**Important**: Never commit the `.env` file to version control. It is included in `.gitignore` by default.

### Testing the API

You can test the API using tools like:
- FastAPI Swagger UI (`/docs` endpoint)
- Postman or similar API testing tools
- `curl` from the command line

Postman example:
1. Create a new POST request to `http://localhost:8000/predict`
2. Set body to raw JSON with the request format shown above
3. Send the request and review the response

### Command-line Testing Example

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100.0,
    "v1": -1.359807,
    "v2": -0.072781,
    "v3": 2.536347,
    "v4": 1.378155,
    "v5": -0.338321,
    "v6": 0.462388,
    "v7": 0.239599,
    "v8": 0.098698,
    "v9": 0.363787,
    "v10": 0.090794,
    "v11": -0.551600,
    "v12": -0.617801,
    "v13": -0.991390,
    "v14": -0.311169,
    "v15": 1.468177,
    "v16": -0.470401,
    "v17": 0.207971,
    "v18": 0.025791,
    "v19": 0.403993,
    "v20": 0.251412,
    "v21": -0.018307,
    "v22": 0.277838,
    "v23": -0.110474,
    "v24": 0.066928,
    "v25": 0.128539,
    "v26": -0.189115,
    "v27": 0.133558,
    "v28": -0.021053,
    "id": 0.0
  }'
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

*Note: The dataset used for this project contains anonymized credit card transactions. No real personal data is stored or processed by this system.*
