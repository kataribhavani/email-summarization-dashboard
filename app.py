from flask import Flask, render_template, jsonify
import traceback
from email_service import fetch_emails
from analytics_service import calculate_metrics, calculate_themes, extract_action_items, calculate_priority_distribution
from sentiment_analyzer import calculate_sentiment_distribution
from user_service import fetch_user_profile

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main dashboard page"""
    return render_template('index.html')

@app.route('/api/emails')
def get_emails():
    """Get email metrics"""
    emails = fetch_emails()
    
    if emails is None:
        return jsonify({'error': 'Failed to fetch emails from API'}), 503
    
    metrics = calculate_metrics(emails)
    
    # Add pending emails details with username extracted from email
    pending_emails = [
        {
            'username': email.get('email', '').split('@')[0],
            'subject': email.get('name', 'No subject')
        }
        for email in emails if email.get('status') == 'pending'
    ]
    metrics['pending_emails'] = pending_emails
    
    return jsonify(metrics)

@app.route('/api/sentiment')
def get_sentiment():
    """Get sentiment distribution"""
    emails = fetch_emails()
    
    if emails is None:
        return jsonify({'error': 'Failed to fetch emails from API'}), 503
    
    sentiment_dist = calculate_sentiment_distribution(emails)
    return jsonify(sentiment_dist)

@app.route('/api/priority')
def get_priority():
    """Get priority distribution"""
    emails = fetch_emails()
    
    if emails is None:
        return jsonify({'error': 'Failed to fetch emails from API'}), 503
    
    priority_dist = calculate_priority_distribution(emails)
    return jsonify(priority_dist)

@app.route('/api/action-items')
def get_action_items():
    """Get emails requiring action"""
    emails = fetch_emails()
    
    if emails is None:
        return jsonify({'error': 'Failed to fetch emails from API'}), 503
    
    # Need to process emails first to extract action items
    calculate_metrics(emails)  # Adds status
    calculate_sentiment_distribution(emails)  # Adds sentiment
    calculate_themes(emails)  # Adds themes
    
    action_items = extract_action_items(emails)
    return jsonify({'items': action_items})

@app.route('/api/themes')
def get_themes():
    """Get theme distribution"""
    emails = fetch_emails()
    
    if emails is None:
        return jsonify({'error': 'Failed to fetch emails from API'}), 503
    
    themes = calculate_themes(emails)
    return jsonify({'themes': themes})

@app.route('/api/user-profile')
def get_user_profile():
    """Get user profile information"""
    profile = fetch_user_profile()
    
    if profile is None:
        return jsonify({'error': 'Failed to fetch user profile from API'}), 503
    
    return jsonify(profile)

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
