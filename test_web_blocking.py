#!/usr/bin/env python3
"""
Test script for web blocking functionality.
Run this as administrator to test the website blocking feature.
"""

import os
import sys
import time
import socket

# Add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from monitoring.web_blocker import WebBlocker, is_domain_blocked


def test_domain_resolution(domain: str) -> bool:
    """Test if a domain can be resolved."""
    try:
        socket.gethostbyname(domain)
        return True
    except socket.gaierror:
        return False
    except Exception:
        return False


def main():
    print("🌐 Web Blocking Test")
    print("=" * 40)
    
    # Load blocked domains
    base_dir = os.path.dirname(os.path.abspath(__file__))
    domains_file = os.path.join(base_dir, "data", "blocked_domains.txt")
    
    if not os.path.exists(domains_file):
        print(f"❌ Blocked domains file not found: {domains_file}")
        return 1
    
    # Create web blocker
    web_blocker = WebBlocker()
    
    # Load domains
    if not web_blocker.load_blocked_domains(domains_file):
        print("❌ Failed to load blocked domains")
        return 1
    
    status = web_blocker.get_status()
    print(f"✅ Loaded {status['blocked_domains_count']} domains")
    print(f"Domains: {', '.join(status['blocked_domains'][:5])}{'...' if len(status['blocked_domains']) > 5 else ''}")
    
    # Test domains before blocking
    print("\n🔍 Testing domains before blocking:")
    test_domains = status['blocked_domains'][:3]  # Test first 3 domains
    for domain in test_domains:
        accessible = test_domain_resolution(domain)
        print(f"  {domain}: {'✅ Accessible' if accessible else '❌ Blocked'}")
    
    # Check if we have admin privileges
    if not web_blocker._is_admin():
        print("\n⚠️ Admin privileges required for web blocking")
        print("Please run this script as administrator")
        return 1
    
    # Start blocking
    print("\n🚫 Starting web blocking...")
    if not web_blocker.start_blocking():
        print("❌ Failed to start web blocking")
        return 1
    
    print("✅ Web blocking started")
    print("Waiting 5 seconds for DNS cache to update...")
    time.sleep(5)
    
    # Test domains after blocking
    print("\n🔍 Testing domains after blocking:")
    for domain in test_domains:
        accessible = test_domain_resolution(domain)
        print(f"  {domain}: {'❌ Still Accessible' if accessible else '✅ Blocked'}")
    
    # Test with our helper function
    print("\n🔍 Testing with helper function:")
    for domain in test_domains:
        blocked = is_domain_blocked(domain)
        print(f"  {domain}: {'✅ Blocked' if blocked else '❌ Accessible'}")
    
    # Stop blocking
    print("\n✅ Stopping web blocking...")
    if not web_blocker.stop_blocking():
        print("❌ Failed to stop web blocking")
        return 1
    
    print("✅ Web blocking stopped")
    print("Waiting 5 seconds for DNS cache to update...")
    time.sleep(5)
    
    # Test domains after stopping
    print("\n🔍 Testing domains after stopping:")
    for domain in test_domains:
        accessible = test_domain_resolution(domain)
        print(f"  {domain}: {'✅ Accessible' if accessible else '❌ Still Blocked'}")
    
    print("\n🎉 Web blocking test completed!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
