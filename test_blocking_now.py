#!/usr/bin/env python3
"""
Quick test to verify website blocking is working.
Run this after starting the blocking feature.
"""

import socket
import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_domain(domain):
    """Test if a domain is accessible."""
    try:
        socket.gethostbyname(domain)
        return True  # Domain is accessible
    except socket.gaierror:
        return False  # Domain is blocked
    except Exception:
        return False  # Other error

def main():
    print("🌐 Testing Website Blocking")
    print("=" * 40)
    
    # Test domains from your blocked list
    test_domains = [
        "facebook.com",
        "instagram.com", 
        "youtube.com",
        "twitter.com",
        "tiktok.com",
        "reddit.com"
    ]
    
    print("Testing if these domains are blocked:")
    print()
    
    for domain in test_domains:
        accessible = test_domain(domain)
        status = "❌ BLOCKED" if not accessible else "✅ ACCESSIBLE"
        print(f"  {domain}: {status}")
    
    print()
    print("If domains show as ❌ BLOCKED, the website blocking is working!")
    print("If domains show as ✅ ACCESSIBLE, the blocking is not active.")
    print()
    print("To activate blocking:")
    print("1. Open the APC application (as administrator)")
    print("2. Go to '🛡️ Blocking' tab")
    print("3. Click 'Start All Blocking' in Quick Actions")
    print("4. Run this test again")

if __name__ == "__main__":
    main()
