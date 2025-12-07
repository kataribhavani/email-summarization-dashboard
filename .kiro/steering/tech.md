# Technology Stack

## Backend
- **Framework**: Flask 3.0.0
- **HTTP Client**: requests 2.31.0
- **NLP**: TextBlob 0.17.1 (sentiment analysis)
- **Language**: Python 3.x

## Frontend
- **HTML5** with Jinja2 templates
- **Vanilla JavaScript** (ES6+)
- **Chart.js 4.4.0** (data visualization)
- **CSS3** with glassmorphism design

## External APIs
- JSONPlaceholder API (`https://jsonplaceholder.typicode.com/comments`) for email data

## Common Commands

### Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Start development server
python app.py

# Server runs on http://localhost:8000
```

### Testing
```bash
# Run validation tests (requires server to be running)
python test_dashboard.py
```

## Dependencies Management
All Python dependencies are tracked in `requirements.txt`. Use `pip freeze > requirements.txt` to update after adding new packages.
