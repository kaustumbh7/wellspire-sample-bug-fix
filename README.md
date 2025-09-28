# Bug Hunt FastAPI

A FastAPI application with intentionally planted bugs for debugging practice.

## Overview

This is a sample FastAPI application that demonstrates common bugs and issues found in real-world applications. Your task is to find and fix all the bugs to make the tests pass.

## Features

- **User Management**: Create and manage users with authentication
- **Item Management**: CRUD operations for items with search functionality
- **Money Transfers**: Transfer money between user accounts
- **Admin Panel**: Administrative endpoints for metrics
- **Background Tasks**: Automated invoice generation

## Getting Started

### Prerequisites

- Python 3.11
- Docker and Docker Compose
- Git

### Running with Docker (Recommended)

1. Clone the repository:

```bash
git clone <repository-url>
cd bug-hunt-fastapi
```

2. Start the application:

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`

### Running Locally

1. Create a virtual environment:

```bash
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set environment variables:

```bash
export DATABASE_URL="sqlite+aiosqlite:///./local.db"
export JWT_SECRET="your_secret_key"
```

4. Run the application:

```bash
./run.sh
```

## Running Tests

### With Docker

```bash
docker-compose exec app ./run_tests.sh
```

### Locally

```bash
./run_tests.sh
```

## API Documentation

Once the application is running, visit:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Your Task

1. **Find the bugs**: Run the tests and identify all failing tests
2. **Fix the bugs**: Implement proper fixes for each issue
3. **Document your work**: Create a `FIXES.md` file documenting:
   - Each bug you found
   - How you fixed it
   - Any AI tools you used and how 
   - Export your AI chats and add them in `/ai_chats` folder
   - Any additional improvements you made

## Acceptance Criteria

- [ ] All tests pass
- [ ] No secrets or sensitive data in code
- [ ] Code follows best practices
- [ ] `FIXES.md` documents all changes
- [ ] Application runs without errors

## AI Tool Usage

You are encouraged to use AI tools to help with debugging, but you must:

1. Document which tools you used in `FIXES.md`
2. Explain how the AI helped you
3. Show your understanding of the fixes

## Suggested Improvements

After fixing the bugs, consider implementing:

- Better error handling
- Input validation
- Security improvements
- Performance optimizations
- Additional tests

## Getting Help

- Check the API documentation at `/docs`
- Review the test files to understand expected behavior
- Use the seed data script to populate test data: `python seed_data.py`

Good luck hunting bugs! 🐛
