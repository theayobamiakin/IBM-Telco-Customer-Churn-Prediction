# IBM Telco Customer Churn Prediction API

REST API for predicting customer churn using trained machine learning models.

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure models are saved in the `saved_models/` directory:
   - `logistic_regression.joblib`
   - `random_forest.joblib`
   - `gradient_boosting.joblib`
   - `adaboost.joblib`
   - `svm.joblib`
   - `knn.joblib`
   - `best_model.joblib`
   - `scaler.joblib`

## Running the API

Start the API server:

```bash
uvicorn api.app:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, interactive API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI Schema: http://localhost:8000/openapi.json

## Endpoints

### GET `/`
Root endpoint with API information.

**Response:**
```json
{
  "message": "IBM Telco Customer Churn Prediction API",
  "version": "1.0.0",
  "docs": "/docs",
  "health": "/health",
  "models": "/models"
}
```

### GET `/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": 7,
  "scaler_loaded": true
}
```

### GET `/models`
List all available models.

**Response:**
```json
{
  "available_models": [
    "logistic_regression",
    "random_forest",
    "gradient_boosting",
    "adaboost",
    "svm",
    "knn",
    "best_model"
  ],
  "best_model": "best_model"
}
```

### POST `/predict`
Predict churn using the best model (default).

**Request Body:**
```json
{
  "SeniorCitizen": 0,
  "tenure": 12,
  "MonthlyCharges": 70.0,
  "TotalCharges": 840.0,
  "gender": "Male",
  "Partner": "Yes",
  "Dependents": "No",
  "PhoneService": "Yes",
  "MultipleLines": "No",
  "InternetService": "Fiber optic",
  "OnlineSecurity": "No",
  "OnlineBackup": "No",
  "DeviceProtection": "No",
  "TechSupport": "No",
  "StreamingTV": "Yes",
  "StreamingMovies": "Yes",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check"
}
```

**Response:**
```json
{
  "churn_prediction": 1,
  "churn_probability": 0.75,
  "model_used": "best_model"
}
```

### POST `/predict/{model_name}`
Predict churn using a specific model.

**Available Models:**
- `logistic_regression`
- `random_forest`
- `gradient_boosting`
- `adaboost`
- `svm`
- `knn`
- `best_model`

**Example:** `POST /predict/random_forest`

Request and response format are the same as `/predict`.

## Input Data Format

### Required Fields

**Numerical:**
- `SeniorCitizen` (int): 0 or 1
- `tenure` (int): Number of months (≥ 0)
- `MonthlyCharges` (float): Monthly charges (≥ 0)
- `TotalCharges` (float, optional): Total charges (≥ 0). Can be None for new customers (will be set to 0)

**Categorical:**
- `gender`: "Male" or "Female"
- `Partner`: "Yes" or "No"
- `Dependents`: "Yes" or "No"
- `PhoneService`: "Yes" or "No"
- `MultipleLines`: "Yes", "No", or "No phone service"
- `InternetService`: "DSL", "Fiber optic", or "No"
- `OnlineSecurity`: "Yes", "No", or "No internet service"
- `OnlineBackup`: "Yes", "No", or "No internet service"
- `DeviceProtection`: "Yes", "No", or "No internet service"
- `TechSupport`: "Yes", "No", or "No internet service"
- `StreamingTV`: "Yes", "No", or "No internet service"
- `StreamingMovies`: "Yes", "No", or "No internet service"
- `Contract`: "Month-to-month", "One year", or "Two year"
- `PaperlessBilling`: "Yes" or "No"
- `PaymentMethod`: "Electronic check", "Mailed check", "Bank transfer (automatic)", or "Credit card (automatic)"

## Example Usage

### Using cURL

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "SeniorCitizen": 0,
    "tenure": 12,
    "MonthlyCharges": 70.0,
    "TotalCharges": 840.0,
    "gender": "Male",
    "Partner": "Yes",
    "Dependents": "No",
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check"
  }'
```

### Using Python

```python
import requests

url = "http://localhost:8000/predict"
data = {
    "SeniorCitizen": 0,
    "tenure": 12,
    "MonthlyCharges": 70.0,
    "TotalCharges": 840.0,
    "gender": "Male",
    "Partner": "Yes",
    "Dependents": "No",
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check"
}

response = requests.post(url, json=data)
print(response.json())
```

### Using the Test Script

Run the provided test script:

```bash
python test_api.py
```

## Response Format

### Success Response (200 OK)
```json
{
  "churn_prediction": 1,
  "churn_probability": 0.75,
  "model_used": "best_model"
}
```

- `churn_prediction`: 0 (no churn) or 1 (churn)
- `churn_probability`: Probability of churn (0.0 to 1.0)
- `model_used`: Name of the model used for prediction

### Error Responses

**400 Bad Request** - Invalid input data
```json
{
  "detail": "Validation error message"
}
```

**404 Not Found** - Model not found
```json
{
  "detail": "Model 'model_name' not found. Available models: [...]"
}
```

**500 Internal Server Error** - Prediction error
```json
{
  "error": "Internal server error",
  "detail": "Error details"
}
```

## Notes

- The preprocessing pipeline exactly matches the training pipeline to ensure accurate predictions
- Models `svm` and `knn` require scaled data (automatically applied)
- Other models use unscaled data
- The `best_model` is determined during training (currently Logistic Regression)

## Troubleshooting

1. **Models not loading**: Ensure all `.joblib` files are in the `saved_models/` directory
2. **Feature mismatch**: The API automatically handles feature ordering and missing features
3. **Scaler not found**: Some models (SVM, KNN) require the scaler. Ensure `scaler.joblib` exists
