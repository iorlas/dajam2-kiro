#!/bin/bash
# Activation script for the backend virtual environment
source venv/bin/activate
echo "Virtual environment activated!"
echo "You can now run: uvicorn main:app --reload"