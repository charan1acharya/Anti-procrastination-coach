"""Input validation utilities for the application."""
import re
from typing import Tuple, Optional


def validate_domain(domain: str) -> Tuple[bool, Optional[str]]:
    """
    Validate a domain name.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not domain:
        return False, "Domain cannot be empty"
    
    domain = domain.strip().lower()
    
    # Remove protocol if present
    domain = re.sub(r'^https?://', '', domain)
    domain = re.sub(r'^www\.', '', domain)
    
    # Basic domain validation regex
    # Allows: letters, numbers, dots, hyphens
    # Must start and end with alphanumeric
    domain_pattern = r'^[a-z0-9]([a-z0-9\-]{0,61}[a-z0-9])?(\.[a-z0-9]([a-z0-9\-]{0,61}[a-z0-9])?)*\.[a-z]{2,}$'
    
    if not re.match(domain_pattern, domain):
        return False, "Invalid domain format. Use format like: example.com"
    
    # Check length
    if len(domain) > 253:  # Max domain length
        return False, "Domain name is too long (max 253 characters)"
    
    # Check for invalid characters
    if '..' in domain:
        return False, "Domain cannot contain consecutive dots"
    
    if domain.startswith('.') or domain.endswith('.'):
        return False, "Domain cannot start or end with a dot"
    
    if domain.startswith('-') or domain.endswith('-'):
        return False, "Domain cannot start or end with a hyphen"
    
    return True, None


def validate_app_name(app_name: str) -> Tuple[bool, Optional[str]]:
    """
    Validate an application name/executable.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not app_name:
        return False, "Application name cannot be empty"
    
    app_name = app_name.strip()
    
    # Check length
    if len(app_name) > 255:
        return False, "Application name is too long (max 255 characters)"
    
    # Windows executable validation
    # Must end with .exe, .bat, .cmd, .com, .scr, or be a valid process name
    invalid_chars = r'[<>:"/\\|?*]'
    if re.search(invalid_chars, app_name):
        return False, f"Application name contains invalid characters: {invalid_chars}"
    
    # Check for reserved Windows names
    reserved_names = [
        'CON', 'PRN', 'AUX', 'NUL',
        'COM1', 'COM2', 'COM3', 'COM4', 'COM5', 'COM6', 'COM7', 'COM8', 'COM9',
        'LPT1', 'LPT2', 'LPT3', 'LPT4', 'LPT5', 'LPT6', 'LPT7', 'LPT8', 'LPT9'
    ]
    name_without_ext = app_name.split('.')[0].upper()
    if name_without_ext in reserved_names:
        return False, f"'{app_name}' is a reserved Windows name"
    
    return True, None


def sanitize_domain(domain: str) -> str:
    """Sanitize and normalize a domain name."""
    if not domain:
        return ""
    
    domain = domain.strip().lower()
    
    # Remove protocol
    domain = re.sub(r'^https?://', '', domain)
    
    # Remove www. prefix (optional, but normalize)
    domain = re.sub(r'^www\.', '', domain)
    
    # Remove trailing slash
    domain = domain.rstrip('/')
    
    return domain


def sanitize_app_name(app_name: str) -> str:
    """Sanitize and normalize an application name."""
    if not app_name:
        return ""
    
    app_name = app_name.strip()
    
    # Convert to lowercase for consistency
    app_name = app_name.lower()
    
    # Ensure .exe extension if no extension present
    if '.' not in app_name:
        app_name = app_name + '.exe'
    
    return app_name

