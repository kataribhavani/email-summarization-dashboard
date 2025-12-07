import requests
from typing import Dict, Optional

USER_API_URL = "https://jsonplaceholder.typicode.com/users/1"
TIMEOUT = 5

def fetch_user_profile() -> Optional[Dict]:
    """
    Fetch user profile data from JSONPlaceholder API.
    Returns user dictionary or None on error.
    """
    try:
        response = requests.get(USER_API_URL, timeout=TIMEOUT)
        response.raise_for_status()
        
        user = response.json()
        
        # Format user data for display
        profile = {
            'id': user.get('id'),
            'name': user.get('name', ''),
            'username': user.get('username', ''),
            'email': user.get('email', ''),
            'phone': user.get('phone', ''),
            'website': user.get('website', ''),
            'company': user.get('company', {}).get('name', ''),
            'address': {
                'street': user.get('address', {}).get('street', ''),
                'suite': user.get('address', {}).get('suite', ''),
                'city': user.get('address', {}).get('city', ''),
                'zipcode': user.get('address', {}).get('zipcode', '')
            }
        }
        
        return profile
    
    except requests.exceptions.Timeout:
        print(f"Error: Request to {USER_API_URL} timed out after {TIMEOUT} seconds")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching user profile: {e}")
        return None
    except ValueError as e:
        print(f"Error parsing JSON response: {e}")
        return None
