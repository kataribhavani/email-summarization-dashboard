from typing import List, Dict
import re

def categorize_status(email: Dict) -> str:
    """
    Categorize email as 'replied' or 'pending'.
    Uses heuristics: longer emails and those without questions are likely replies.
    """
    body = email.get('body', '')
    
    # Heuristic: emails with questions are pending
    if '?' in body:
        return 'pending'
    
    # Heuristic: longer emails (>100 chars) are more likely replies
    if len(body) > 100:
        return 'replied'
    
    # Default: alternate for simulation
    return 'replied' if email.get('id', 0) % 2 == 0 else 'pending'

def extract_theme(email: Dict) -> str:
    """
    Extract theme from email body using keyword matching.
    """
    body = email.get('body', '').lower()
    
    # Define theme keywords
    themes = {
        'technical': ['error', 'bug', 'issue', 'problem', 'fix', 'code', 'system'],
        'business': ['meeting', 'project', 'deadline', 'budget', 'client', 'proposal'],
        'support': ['help', 'question', 'how', 'please', 'need', 'assist'],
        'feedback': ['feedback', 'review', 'comment', 'suggestion', 'opinion'],
        'update': ['update', 'status', 'progress', 'report', 'inform']
    }
    
    # Count keyword matches for each theme
    theme_scores = {}
    for theme, keywords in themes.items():
        score = sum(1 for keyword in keywords if keyword in body)
        if score > 0:
            theme_scores[theme] = score
    
    # Return theme with highest score, or 'general' if no matches
    if theme_scores:
        return max(theme_scores, key=theme_scores.get)
    return 'general'

def calculate_metrics(emails: List[Dict]) -> Dict:
    """
    Calculate email metrics including counts and categorization.
    """
    if not emails:
        return {
            'total_count': 0,
            'arrived': 0,
            'replied': 0,
            'pending': 0
        }
    
    replied_count = 0
    pending_count = 0
    
    for email in emails:
        status = categorize_status(email)
        email['status'] = status
        
        if status == 'replied':
            replied_count += 1
        else:
            pending_count += 1
    
    return {
        'total_count': len(emails),
        'arrived': len(emails),
        'replied': replied_count,
        'pending': pending_count
    }

def calculate_themes(emails: List[Dict]) -> List[Dict]:
    """
    Calculate theme distribution across emails.
    """
    if not emails:
        return []
    
    theme_counts = {}
    
    for email in emails:
        theme = extract_theme(email)
        email['theme'] = theme
        theme_counts[theme] = theme_counts.get(theme, 0) + 1
    
    # Convert to list of dicts and sort by count
    themes = [{'name': name, 'count': count} for name, count in theme_counts.items()]
    themes.sort(key=lambda x: x['count'], reverse=True)
    
    return themes

def categorize_priority(email: Dict) -> str:
    """
    Categorize email priority based on urgency and reply need.
    Categories:
    - urgent_reply: Urgent and needs reply
    - important_reply: Important and needs reply
    - not_urgent_reply: Not urgent but needs reply
    - no_action: Not urgent and no reply needed
    """
    body = email.get('body', '').lower()
    
    # Check for urgent keywords
    urgent_keywords = ['urgent', 'asap', 'critical', 'immediately', 'emergency']
    is_urgent = any(keyword in body for keyword in urgent_keywords)
    
    # Check for important keywords
    important_keywords = ['important', 'priority', 'deadline', 'meeting', 'project']
    is_important = any(keyword in body for keyword in important_keywords)
    
    # Check if reply is needed (questions or action words)
    needs_reply = '?' in body or any(word in body for word in ['please', 'need', 'help', 'respond', 'reply'])
    
    # Categorize based on urgency and reply need
    if is_urgent and needs_reply:
        return 'urgent_reply'
    elif is_important and needs_reply:
        return 'important_reply'
    elif needs_reply:
        return 'not_urgent_reply'
    else:
        return 'no_action'

def calculate_priority_distribution(emails: List[Dict]) -> Dict:
    """
    Calculate priority distribution across emails.
    """
    if not emails:
        return {
            'urgent_reply': 0,
            'important_reply': 0,
            'not_urgent_reply': 0,
            'no_action': 0
        }
    
    priority_counts = {
        'urgent_reply': 0,
        'important_reply': 0,
        'not_urgent_reply': 0,
        'no_action': 0
    }
    
    for email in emails:
        priority = categorize_priority(email)
        email['priority'] = priority
        priority_counts[priority] += 1
    
    return priority_counts

def extract_action_items(emails: List[Dict]) -> List[Dict]:
    """
    Extract emails that require action.
    Action items are emails with questions or urgent keywords.
    """
    action_items = []
    
    urgent_keywords = ['urgent', 'asap', 'important', 'critical', 'immediately', '?']
    
    for email in emails:
        body = email.get('body', '').lower()
        
        # Check if email needs action
        needs_action = any(keyword in body for keyword in urgent_keywords)
        email['needs_action'] = needs_action
        
        if needs_action:
            reason = 'Contains question' if '?' in body else 'Marked as urgent'
            action_items.append({
                'id': email.get('id'),
                'subject': email.get('name', 'No subject'),
                'reason': reason,
                'body': email.get('body', '')[:100] + '...'  # Truncate for display
            })
    
    return action_items
