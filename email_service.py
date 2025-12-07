import requests
from typing import List, Dict, Optional

API_URL = "https://jsonplaceholder.typicode.com/comments"
TIMEOUT = 5

def fetch_emails() -> Optional[List[Dict]]:
    """
    Fetch email data from JSONPlaceholder API.
    Returns list of email dictionaries or None on error.
    """
    try:
        response = requests.get(API_URL, timeout=TIMEOUT)
        response.raise_for_status()
        
        comments = response.json()
        
        # Transform comments into email format
        emails = []
        for comment in comments:
            email = {
                'id': comment.get('id'),
                'email': comment.get('email', ''),
                'name': comment.get('name', ''),  # Use as subject
                'body': comment.get('body', '')
            }
            emails.append(email)
        
        return emails
    
    except requests.exceptions.Timeout:
        print(f"Error: Request to {API_URL} timed out after {TIMEOUT} seconds")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching emails: {e}")
        return None
    except ValueError as e:
        print(f"Error parsing JSON response: {e}")
        return None
