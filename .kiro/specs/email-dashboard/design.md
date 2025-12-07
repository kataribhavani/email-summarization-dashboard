# Email Dashboard Design Document

## Overview

The Email Summarize Dashboard is a Flask-based web application that provides real-time analytics and insights from email data retrieved via the JSONPlaceholder API. The application features a glassmorphism-styled interface displaying email metrics, sentiment analysis, and actionable items. All data processing occurs in-memory without database persistence.

## Architecture

The application follows a simple client-server architecture:

```
┌─────────────────┐
│   Browser UI    │
│ (Glassmorphism) │
└────────┬────────┘
         │ HTTP
         ▼
┌─────────────────┐
│  Flask Server   │
│   (Port 8000)   │
└────────┬────────┘
         │ HTTPS
         ▼
┌─────────────────┐
│ JSONPlaceholder │
│      API        │
└─────────────────┘
```

**Components:**
- Frontend: HTML/CSS/JavaScript with glassmorphism styling and Chart.js for visualizations
- Backend: Flask REST API that fetches, processes, and serves email data
- External API: JSONPlaceholder comments endpoint as email data source

## Components and Interfaces

### Backend Components

#### 1. Flask Application (`app.py`)
- Main application entry point
- Route handlers for API endpoints
- Server configuration (port 8000, virtual environment)

#### 2. Email Service (`email_service.py`)
- Fetches data from JSONPlaceholder API
- Transforms comment data into email format
- Error handling for API failures

#### 3. Analytics Service (`analytics_service.py`)
- Calculates email metrics (counts, themes)
- Performs sentiment analysis on email content
- Identifies action items from email summaries
- Categorizes emails as replied/pending

#### 4. Sentiment Analyzer (`sentiment_analyzer.py`)
- Analyzes text sentiment (positive, neutral, negative)
- Returns sentiment scores and classifications

### Frontend Components

#### 1. Dashboard HTML (`templates/index.html`)
- Main dashboard layout
- Glassmorphism styling
- Chart containers

#### 2. Dashboard JavaScript (`static/js/dashboard.js`)
- Fetches data from Flask API
- Renders charts using Chart.js
- Updates UI dynamically

#### 3. Styles (`static/css/styles.css`)
- Glassmorphism effects (backdrop-filter, transparency)
- Responsive layout
- Chart styling

### API Endpoints

```
GET /api/emails
Response: {
  "total_count": number,
  "arrived": number,
  "replied": number,
  "pending": number
}

GET /api/sentiment
Response: {
  "positive": number,
  "neutral": number,
  "negative": number
}

GET /api/action-items
Response: {
  "items": [
    {
      "id": number,
      "subject": string,
      "reason": string,
      "body": string
    }
  ]
}

GET /api/themes
Response: {
  "themes": [
    {
      "name": string,
      "count": number
    }
  ]
}
```

## Data Models

### Email Model
```python
{
  "id": int,
  "email": str,
  "name": str,  # Used as subject
  "body": str,
  "sentiment": str,  # "positive", "neutral", "negative"
  "status": str,  # "replied", "pending"
  "needs_action": bool,
  "theme": str
}
```

### Metrics Model
```python
{
  "total_count": int,
  "arrived": int,
  "replied": int,
  "pending": int
}
```

### Sentiment Model
```python
{
  "positive": int,
  "neutral": int,
  "negative": int
}
```

### Action Item Model
```python
{
  "id": int,
  "subject": str,
  "reason": str,
  "body": str
}
```

### Theme Model
```python
{
  "name": str,
  "count": int
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: Email count accuracy
*For any* email dataset retrieved from the API, the total count displayed should equal the number of emails in the dataset, and replied count + pending count should equal the total count.
**Validates: Requirements 2.1, 5.1**

### Property 2: Chart data consistency
*For any* email dataset, the counts displayed in charts (arrived, replied, pending) should match the actual categorization of emails in the dataset.
**Validates: Requirements 1.2, 2.2, 2.3**

### Property 3: Sentiment completeness and distribution
*For any* email dataset, every email should have a sentiment assigned, and the sum of positive, neutral, and negative sentiment counts should equal the total number of emails.
**Validates: Requirements 3.1, 3.2, 3.3**

### Property 4: Action item extraction accuracy
*For any* email dataset, all action items extracted should be present in the original dataset, and each action item should contain both subject and reason fields.
**Validates: Requirements 4.1, 4.2, 4.3**

### Property 5: Theme categorization completeness
*For any* email dataset, every email should be assigned to a theme, and the sum of all theme counts should equal the total number of emails.
**Validates: Requirements 5.2, 5.4**

### Property 6: HTTP response correctness
*For any* valid API request to the Flask server, the response should have a 2xx HTTP status code, and for any invalid request, the response should have an appropriate 4xx or 5xx status code.
**Validates: Requirements 6.4**

### Property 7: Data freshness
*For any* data request to the dashboard, the system should make a fresh API call to the Email API rather than serving cached or stale data.
**Validates: Requirements 7.4**

## Error Handling

### API Failures
- Network errors when calling JSONPlaceholder API
- Timeout handling (5 second timeout)
- Invalid JSON responses
- HTTP error status codes (4xx, 5xx)
- Display user-friendly error messages on the dashboard

### Data Processing Errors
- Empty email datasets
- Malformed email data (missing fields)
- Sentiment analysis failures (fallback to "neutral")
- Theme extraction failures (fallback to "general")

### Server Errors
- Port 8000 already in use
- Virtual environment not activated
- Missing dependencies
- Graceful degradation when charts cannot render

## Testing Strategy

Given the fast-track requirements, testing will be minimal and focused on validation at key milestones.

### Manual Validation Points
1. **Milestone 1**: Verify Flask server starts on port 8000 and serves the dashboard
2. **Milestone 2**: Verify API integration fetches data from JSONPlaceholder
3. **Milestone 3**: Verify all charts render with correct data
4. **Milestone 4**: Verify glassmorphism styling is applied correctly

### Property-Based Testing (Optional)
If time permits, property-based tests can be implemented using the `hypothesis` library for Python to validate the correctness properties defined above. Each property would be tested with randomly generated email datasets to ensure the system behaves correctly across all inputs.

### Unit Testing (Optional)
Basic unit tests for core functions:
- Email data transformation
- Sentiment analysis logic
- Theme categorization
- Action item extraction

## Implementation Notes

### Virtual Environment Setup
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install flask requests textblob
```

### Glassmorphism CSS Properties
```css
backdrop-filter: blur(10px);
background: rgba(255, 255, 255, 0.1);
border: 1px solid rgba(255, 255, 255, 0.2);
box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
```

### Sentiment Analysis Approach
Use TextBlob library for simple sentiment analysis:
- Polarity > 0.1: Positive
- Polarity < -0.1: Negative
- Otherwise: Neutral

### Theme Extraction
Extract themes from email body using keyword matching or simple NLP:
- Common keywords grouped into themes
- Fallback to "General" for unmatched content

### Status Determination
Determine replied/pending status based on:
- Email length (longer emails more likely to be replies)
- Presence of question marks (questions are pending)
- Random distribution for simulation purposes
