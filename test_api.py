"""
Test script for the IBM Telco Churn Prediction API.
"""

import requests
import json
from typing import Dict, Any


API_BASE_URL = "http://localhost:8000"


def test_health_check():
    """Test the health check endpoint."""
    print("Testing /health endpoint...")
    response = requests.get(f"{API_BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()


def test_list_models():
    """Test the models list endpoint."""
    print("Testing /models endpoint...")
    response = requests.get(f"{API_BASE_URL}/models")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()


def test_predict(customer_data: Dict[str, Any], model_name: str = None):
    """Test the prediction endpoint."""
    endpoint = f"{API_BASE_URL}/predict"
    if model_name:
        endpoint += f"/{model_name}"
        print(f"Testing /predict/{model_name} endpoint...")
    else:
        print("Testing /predict endpoint (best model)...")
    
    response = requests.post(endpoint, json=customer_data)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"Error: {response.text}")
    print()


def main():
    """Run all tests."""
    print("=" * 80)
    print("IBM Telco Churn Prediction API - Test Suite")
    print("=" * 80)
    print()
    
    # Sample customer data (high churn risk)
    sample_customer_high_risk = {
        "SeniorCitizen": 0,
        "tenure": 1,
        "MonthlyCharges": 79.85,
        "TotalCharges": 79.85,
        "gender": "Male",
        "Partner": "No",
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
    
    # Sample customer data (low churn risk)
    sample_customer_low_risk = {
        "SeniorCitizen": 0,
        "tenure": 72,
        "MonthlyCharges": 20.0,
        "TotalCharges": 1440.0,
        "gender": "Female",
        "Partner": "Yes",
        "Dependents": "Yes",
        "PhoneService": "Yes",
        "MultipleLines": "Yes",
        "InternetService": "DSL",
        "OnlineSecurity": "Yes",
        "OnlineBackup": "Yes",
        "DeviceProtection": "Yes",
        "TechSupport": "Yes",
        "StreamingTV": "No",
        "StreamingMovies": "No",
        "Contract": "Two year",
        "PaperlessBilling": "No",
        "PaymentMethod": "Credit card (automatic)"
    }
    
    try:
        # Test health check
        test_health_check()
        
        # Test list models
        test_list_models()
        
        # Test prediction with best model (high risk customer)
        print("Testing prediction for HIGH RISK customer:")
        test_predict(sample_customer_high_risk)
        
        # Test prediction with best model (low risk customer)
        print("Testing prediction for LOW RISK customer:")
        test_predict(sample_customer_low_risk)
        
        # Test prediction with specific models
        print("Testing prediction with logistic_regression:")
        test_predict(sample_customer_high_risk, "logistic_regression")
        
        print("Testing prediction with random_forest:")
        test_predict(sample_customer_high_risk, "random_forest")
        
        print("=" * 80)
        print("All tests completed!")
        print("=" * 80)
        
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API. Make sure the server is running:")
        print("  uvicorn api.app:app --reload")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
