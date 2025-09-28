#!/bin/bash

# Run tests script
echo "Running Bug Hunt API tests..."

# Check if running in Docker or locally
if [ -f "/.dockerenv" ] || [ -n "$DOCKER_CONTAINER" ]; then
    echo "Running tests in Docker container..."
    pytest tests/ -v
else
    echo "Running tests locally..."
    
    # Check if virtual environment exists
    if [ ! -d "venv" ]; then
        echo "Creating virtual environment..."
        python3.11 -m venv venv
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Install dependencies
    echo "Installing dependencies..."
    pip install -r requirements.txt
    
    # Set test environment variables
    export DATABASE_URL="sqlite+aiosqlite:///./test.db"
    export JWT_SECRET="test_secret_key"
    
    # Run tests
    pytest tests/ -v
fi
