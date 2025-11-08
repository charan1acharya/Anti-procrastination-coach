import os
import socket
import threading
import time
from typing import List, Callable, Optional
import winreg
import subprocess


class WebBlocker:
    """Blocks websites by modifying the Windows hosts file."""
    
    def __init__(self, on_block: Optional[Callable[[str], None]] = None):
        self.on_block = on_block
        self.hosts_file = r"C:\Windows\System32\drivers\etc\hosts"
        self.blocked_domains = []
        self.is_blocking = False
        self._lock = threading.Lock()
        
    def load_blocked_domains(self, domains_file: str) -> bool:
        """Load blocked domains from file."""
        try:
            if os.path.exists(domains_file):
                with open(domains_file, 'r', encoding='utf-8') as f:
                    domains = [line.strip() for line in f.readlines() if line.strip() and not line.startswith('#')]
                self.blocked_domains = domains
                print(f"Loaded {len(domains)} blocked domains")
                return True
            else:
                print(f"Blocked domains file not found: {domains_file}")
                return False
        except Exception as e:
            print(f"Error loading blocked domains: {e}")
            return False
    
    def start_blocking(self) -> bool:
        """Start blocking websites by modifying hosts file."""
        if not self.blocked_domains:
            print("No domains to block. Load blocked domains first.")
            return False
            
        try:
            # Check if we have admin privileges
            if not self._is_admin():
                print("Admin privileges required to modify hosts file")
                return False
            
            # Backup current hosts file
            self._backup_hosts_file()
            
            # Add blocking entries
            with self._lock:
                self._add_blocking_entries()
            
            self.is_blocking = True
            print(f"Started blocking {len(self.blocked_domains)} domains")
            
            # Flush DNS cache
            self._flush_dns_cache()
            
            return True
            
        except Exception as e:
            print(f"Error starting web blocking: {e}")
            return False
    
    def stop_blocking(self) -> bool:
        """Stop blocking websites by restoring hosts file."""
        try:
            if not self._is_admin():
                print("Admin privileges required to modify hosts file")
                return False
            
            with self._lock:
                self._remove_blocking_entries()
            
            self.is_blocking = False
            print("Stopped web blocking")
            
            # Flush DNS cache
            self._flush_dns_cache()
            
            return True
            
        except Exception as e:
            print(f"Error stopping web blocking: {e}")
            return False
    
    def _is_admin(self) -> bool:
        """Check if the application has admin privileges."""
        try:
            result = subprocess.run(['net', 'session'], 
                                  stderr=subprocess.DEVNULL, 
                                  stdin=subprocess.DEVNULL,
                                  capture_output=True)
            return result.returncode == 0
        except:
            return False
    
    def _backup_hosts_file(self) -> None:
        """Create a backup of the current hosts file."""
        backup_file = self.hosts_file + ".apc_backup"
        if os.path.exists(self.hosts_file) and not os.path.exists(backup_file):
            with open(self.hosts_file, 'r', encoding='utf-8') as src:
                with open(backup_file, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())
            print(f"Backed up hosts file to {backup_file}")
    
    def _add_blocking_entries(self) -> None:
        """Add blocking entries to hosts file."""
        # Read current hosts file
        current_content = ""
        if os.path.exists(self.hosts_file):
            with open(self.hosts_file, 'r', encoding='utf-8') as f:
                current_content = f.read()
        
        # Check if APC blocking section already exists
        if "# APC BLOCKING START" in current_content:
            # Remove existing APC section
            lines = current_content.split('\n')
            start_idx = None
            end_idx = None
            for i, line in enumerate(lines):
                if "# APC BLOCKING START" in line:
                    start_idx = i
                elif "# APC BLOCKING END" in line:
                    end_idx = i
                    break
            
            if start_idx is not None and end_idx is not None:
                lines = lines[:start_idx] + lines[end_idx + 1:]
                current_content = '\n'.join(lines)
        
        # Add new blocking entries
        blocking_entries = [
            "",
            "# APC BLOCKING START",
            "# Anti-Procrastination Companion - Blocked Domains",
            "# Generated automatically - Do not edit manually"
        ]
        
        for domain in self.blocked_domains:
            blocking_entries.append(f"127.0.0.1 {domain}")
            blocking_entries.append(f"127.0.0.1 www.{domain}")
        
        blocking_entries.extend([
            "# APC BLOCKING END",
            ""
        ])
        
        # Write updated hosts file
        new_content = current_content + '\n'.join(blocking_entries)
        with open(self.hosts_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"Added {len(self.blocked_domains)} domains to hosts file")
    
    def _remove_blocking_entries(self) -> None:
        """Remove APC blocking entries from hosts file."""
        if not os.path.exists(self.hosts_file):
            return
        
        with open(self.hosts_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Remove APC blocking section
        start_idx = None
        end_idx = None
        for i, line in enumerate(lines):
            if "# APC BLOCKING START" in line:
                start_idx = i
            elif "# APC BLOCKING END" in line:
                end_idx = i
                break
        
        if start_idx is not None and end_idx is not None:
            lines = lines[:start_idx] + lines[end_idx + 1:]
            
            with open(self.hosts_file, 'w', encoding='utf-8') as f:
                f.writelines(lines)
            
            print("Removed APC blocking entries from hosts file")
    
    def _flush_dns_cache(self) -> None:
        """Flush DNS cache to apply changes immediately."""
        try:
            subprocess.run(['ipconfig', '/flushdns'], 
                         capture_output=True, 
                         check=True)
            print("DNS cache flushed")
        except subprocess.CalledProcessError as e:
            print(f"Failed to flush DNS cache: {e}")
    
    def get_status(self) -> dict:
        """Get current blocking status."""
        return {
            'is_blocking': self.is_blocking,
            'blocked_domains_count': len(self.blocked_domains),
            'blocked_domains': self.blocked_domains.copy()
        }
    
    def test_domain(self, domain: str) -> bool:
        """Test if a domain is currently blocked."""
        try:
            # Try to resolve the domain
            socket.gethostbyname(domain)
            return False  # Domain resolved, not blocked
        except socket.gaierror:
            return True   # Domain not resolved, likely blocked
        except Exception:
            return False  # Other error, assume not blocked


def is_domain_blocked(domain: str) -> bool:
    """Check if a domain is currently blocked."""
    try:
        socket.gethostbyname(domain)
        return False
    except socket.gaierror:
        return True
    except Exception:
        return False
