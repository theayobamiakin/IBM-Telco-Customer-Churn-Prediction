#!/bin/bash
# Quick start script for the Churn Prediction API

echo "Starting IBM Telco Churn Prediction API..."
echo "API will be available at http://localhost:8000"
echo "Interactive docs at http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

uvicorn api.app:app --reload --host 0.0.0.0 --port 8000
