# Project Structure

## Root Directory
```
/
├── app.py                    # Flask application entry point and route definitions
├── email_service.py          # External API integration for fetching email data
├── analytics_service.py      # Email categorization, metrics, and theme extraction
├── sentiment_analyzer.py     # Sentiment analysis using TextBlob
├── test_dashboard.py         # Validation script for API endpoints
├── requirements.txt          # Python dependencies
├── static/                   # Static assets
│   ├── css/
│   │   └── styles.css       # Glassmorphism UI styles
│   └── js/
│       └── dashboard.js     # Frontend logic, Chart.js integration
└── templates/
    └── index.html           # Main dashboard HTML template
```

## Architecture Patterns

### Backend (Flask)
- **Service Layer Pattern**: Business logic separated into service modules
  - `email_service.py`: Data fetching
  - `analytics_service.py`: Email analysis and metrics
  - `sentiment_analyzer.py`: NLP processing
- **RESTful API**: JSON endpoints under `/api/*`
- **Error Handling**: Centralized error handlers for 404/500, service-level error handling with fallbacks

### Frontend
- **Vanilla JavaScript**: No framework dependencies
- **Async/Await**: Modern promise-based API calls
- **Chart.js**: Declarative chart configuration with destroy/recreate pattern
- **XSS Prevention**: HTML escaping for user-generated content

## Code Organization Principles

1. **Separation of Concerns**: Each service module has a single responsibility
2. **Type Hints**: Python functions use type annotations for clarity
3. **Error Resilience**: Services return `None` or default values on failure
4. **Stateless Design**: No session management, all data fetched fresh per request
5. **Data Enrichment**: Email objects are enriched with computed fields (status, sentiment, theme) during processing

## Naming Conventions
- **Python**: `snake_case` for functions and variables
- **JavaScript**: `camelCase` for functions and variables
- **CSS**: `kebab-case` for class names
- **API Routes**: `/api/resource-name` pattern
