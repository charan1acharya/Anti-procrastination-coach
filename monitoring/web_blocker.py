import os
import sys
import socket
import threading
import time
from typing import List, Callable, Optional
import winreg
import subprocess

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from utils.constants import HOSTS_FILE, BACKUP_KEEP_COUNT
except ImportError:
    # Fallback values if constants can't be imported
    HOSTS_FILE = r"C:\Windows\System32\drivers\etc\hosts"
    BACKUP_KEEP_COUNT = 5


class WebBlocker:
    """Blocks websites by modifying the Windows hosts file."""
    
    def __init__(self, on_block: Optional[Callable[[str], None]] = None):
        self.on_block = on_block
        self.hosts_file = HOSTS_FILE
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
            print("❌ No domains to block. Load blocked domains first.")
            return False
        
        print(f"🔍 Checking admin privileges...")
        try:
            # Check if we have admin privileges
            if not self._is_admin():
                print("❌ Admin privileges required to modify hosts file")
                print("   Please run the application as Administrator")
                return False
            print("✅ Admin privileges confirmed")
            
            # Check if hosts file exists and is writable
            print(f"🔍 Checking hosts file: {self.hosts_file}")
            if not os.path.exists(self.hosts_file):
                print(f"❌ Hosts file not found at: {self.hosts_file}")
                return False
            
            # Test write access
            try:
                with open(self.hosts_file, 'r', encoding='utf-8') as f:
                    test_content = f.read()
                print("✅ Hosts file is readable")
            except PermissionError:
                print("❌ Permission denied: Cannot read hosts file")
                return False
            except Exception as e:
                print(f"❌ Error reading hosts file: {e}")
                return False
            
            # Backup current hosts file
            print("💾 Creating backup...")
            self._backup_hosts_file()
            
            # Add blocking entries
            print("📝 Adding blocking entries...")
            with self._lock:
                try:
                    self._add_blocking_entries()
                    print("✅ Blocking entries added successfully")
                except PermissionError:
                    print("❌ Permission denied: Cannot write to hosts file")
                    print("   Make sure you're running as Administrator")
                    return False
                except Exception as e:
                    print(f"❌ Error adding blocking entries: {e}")
                    import traceback
                    traceback.print_exc()
                    return False
            
            self.is_blocking = True
            print(f"✅ Started blocking {len(self.blocked_domains)} domains")
            
            # Flush DNS cache
            print("🔄 Flushing DNS cache...")
            self._flush_dns_cache()
            
            return True
            
        except Exception as e:
            print(f"❌ Error starting web blocking: {e}")
            import traceback
            traceback.print_exc()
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
<<<<<<< HEAD
            # Method 1: Use ctypes (Windows API) - most reliable
            try:
                import ctypes
                is_admin_ctypes = ctypes.windll.shell32.IsUserAnAdmin() != 0
                if is_admin_ctypes:
                    return True
            except Exception as e:
                print(f"⚠️ ctypes admin check failed: {e}")
            
            # Method 2: Use net session command
            result = subprocess.run(['net', 'session'], 
                                  stderr=subprocess.DEVNULL, 
                                  stdin=subprocess.DEVNULL,
                                  capture_output=True,
                                  timeout=5)
            is_admin = result.returncode == 0
            
            if not is_admin:
                print(f"⚠️ Admin check failed. Return code: {result.returncode}")
                if result.stderr:
                    print(f"   Error: {result.stderr.decode('utf-8', errors='ignore')}")
                if result.stdout:
                    output = result.stdout.decode('utf-8', errors='ignore')
                    if 'Access is denied' in output or 'access denied' in output.lower():
                        print("   Access denied - not running as administrator")
            
            return is_admin
        except subprocess.TimeoutExpired:
            print("⚠️ Admin check timed out")
            return False
        except Exception as e:
            print(f"⚠️ Admin check exception: {e}")
=======
            result = subprocess.run(['net', 'session'], 
                                  stderr=subprocess.DEVNULL, 
                                  stdin=subprocess.DEVNULL,
                                  capture_output=True)
            return result.returncode == 0
        except:
>>>>>>> 2bb6e55f8eb93fe79d3c04452be7585bc427645b
            return False
    
    def _backup_hosts_file(self) -> None:
        """Create a timestamped backup of the current hosts file."""
        if not os.path.exists(self.hosts_file):
            return
        
        # Use timestamped backup to avoid overwriting
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = self.hosts_file + f".apc_backup_{timestamp}"
        
        # Also keep a "latest" backup for easy restoration
        latest_backup = self.hosts_file + ".apc_backup_latest"
        
        try:
            with open(self.hosts_file, 'r', encoding='utf-8') as src:
                content = src.read()
                
            # Create timestamped backup
            with open(backup_file, 'w', encoding='utf-8') as dst:
                dst.write(content)
            
            # Update latest backup
            with open(latest_backup, 'w', encoding='utf-8') as dst:
                dst.write(content)
            
            print(f"✅ Backed up hosts file to {backup_file}")
            print(f"   Latest backup: {latest_backup}")
            
            # Keep only last 5 backups to avoid disk space issues
            self._cleanup_old_backups()
            
        except Exception as e:
            print(f"⚠️ Warning: Could not create backup: {e}")
    
    def _cleanup_old_backups(self) -> None:
        """Keep only the 5 most recent backups."""
        try:
            import glob
            backup_dir = os.path.dirname(self.hosts_file)
            backup_pattern = os.path.join(backup_dir, "hosts.apc_backup_*")
            backups = glob.glob(backup_pattern)
            
            # Sort by modification time, newest first
            backups.sort(key=os.path.getmtime, reverse=True)
            
            # Remove backups beyond the most recent ones
            for old_backup in backups[BACKUP_KEEP_COUNT:]:
                try:
                    os.remove(old_backup)
                    print(f"   Removed old backup: {os.path.basename(old_backup)}")
                except Exception:
                    pass
        except Exception:
            pass  # Non-critical, continue if cleanup fails
    
    def _add_blocking_entries(self) -> None:
        """Add blocking entries to hosts file."""
        # Read current hosts file
        current_content = ""
        if os.path.exists(self.hosts_file):
            try:
                with open(self.hosts_file, 'r', encoding='utf-8') as f:
                    current_content = f.read()
            except Exception as e:
                print(f"❌ Error reading hosts file: {e}")
                raise
        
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
        new_content = current_content.rstrip() + '\n' + '\n'.join(blocking_entries)
        try:
            # Try to write the file
            with open(self.hosts_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"✅ Added {len(self.blocked_domains)} domains to hosts file")
        except PermissionError as e:
            print(f"❌ Permission denied writing to hosts file: {e}")
            raise
        except Exception as e:
            print(f"❌ Error writing to hosts file: {e}")
            raise
    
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
    
    def diagnose(self) -> dict:
        """Run diagnostics to check if blocking can work."""
        diagnostics = {
            'admin_privileges': False,
            'hosts_file_exists': False,
            'hosts_file_readable': False,
            'hosts_file_writable': False,
            'domains_loaded': len(self.blocked_domains) > 0,
            'domains_count': len(self.blocked_domains),
            'errors': []
        }
        
        # Check admin privileges
        try:
            diagnostics['admin_privileges'] = self._is_admin()
            if not diagnostics['admin_privileges']:
                diagnostics['errors'].append("Not running as Administrator")
        except Exception as e:
            diagnostics['errors'].append(f"Admin check failed: {e}")
        
        # Check hosts file
        diagnostics['hosts_file_exists'] = os.path.exists(self.hosts_file)
        if not diagnostics['hosts_file_exists']:
            diagnostics['errors'].append(f"Hosts file not found: {self.hosts_file}")
        else:
            # Test read access
            try:
                with open(self.hosts_file, 'r', encoding='utf-8') as f:
                    f.read()
                diagnostics['hosts_file_readable'] = True
            except Exception as e:
                diagnostics['errors'].append(f"Cannot read hosts file: {e}")
            
            # Test write access (by trying to read in write mode)
            try:
                # We can't actually write without admin, but we can check if file is accessible
                if diagnostics['admin_privileges']:
                    # Try to open in append mode to test write access
                    with open(self.hosts_file, 'a', encoding='utf-8') as f:
                        pass
                    diagnostics['hosts_file_writable'] = True
                else:
                    diagnostics['errors'].append("Cannot test write access without admin privileges")
            except PermissionError:
                diagnostics['errors'].append("Permission denied: Cannot write to hosts file")
            except Exception as e:
                diagnostics['errors'].append(f"Error testing write access: {e}")
        
        if not diagnostics['domains_loaded']:
            diagnostics['errors'].append("No blocked domains loaded")
        
        return diagnostics


def is_domain_blocked(domain: str) -> bool:
    """Check if a domain is currently blocked."""
    try:
        socket.gethostbyname(domain)
        return False
    except socket.gaierror:
        return True
    except Exception:
        return False
