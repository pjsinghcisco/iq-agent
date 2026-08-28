#!/usr/bin/env python3
"""
extract-cookie-and-sync.py — Extract Circuit cookie from browser and sync to EC2

This script:
1. Opens Circuit in your default browser
2. Waits for you to authenticate (if needed)
3. Extracts the cookie via AppleScript (macOS) or DevTools instructions
4. Saves locally and syncs to EC2

Usage:
    python extract-cookie-and-sync.py
    python extract-cookie-and-sync.py --no-sync  # Just save locally
"""

import subprocess
import sys
import os
import time
from pathlib import Path

# Configuration
EC2_HOST = os.environ.get("EC2_HOST", "100.52.218.42")
EC2_KEY = os.environ.get("EC2_KEY_PATH", str(Path.home() / "Downloads" / "CX-AGENT.pem"))
EC2_USER = os.environ.get("EC2_USER", "ec2-user")
EC2_COOKIE_PATH = os.environ.get("EC2_COOKIE_PATH", "/opt/cx-agent/.circuit/cookie")
LOCAL_COOKIE_PATH = Path.home() / ".circuit" / "cookie"

COOKIE_NAMES = ["cisco_brain_id_prod_v2", "cisco_brain_id_prod", "cisco_brain_id_prodr2"]


def get_cookie_from_chrome_applescript():
    """Try to get cookie from Chrome via AppleScript (macOS only)."""
    # This requires Chrome to have the cookie and be running
    # AppleScript can't read HttpOnly cookies directly, so this is limited
    
    script = '''
    tell application "Google Chrome"
        set cookieVal to ""
        repeat with w in windows
            repeat with t in tabs of w
                if URL of t contains "circuit.cisco.com" then
                    -- Execute JS to get cookie (won't work for HttpOnly)
                    set jsResult to execute t javascript "document.cookie"
                    return jsResult
                end if
            end repeat
        end repeat
        return ""
    end tell
    '''
    
    try:
        result = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip()
    except Exception as e:
        print(f"AppleScript failed: {e}")
        return None


def prompt_for_manual_cookie():
    """Guide user to manually extract cookie."""
    print("""
╔═══════════════════════════════════════════════════════════════════════╗
║                    MANUAL COOKIE EXTRACTION                           ║
╠═══════════════════════════════════════════════════════════════════════╣
║                                                                       ║
║  Please follow these steps in Chrome:                                 ║
║                                                                       ║
║  1. Go to https://circuit.cisco.com                                   ║
║  2. Complete Duo authentication if prompted                           ║
║  3. Open DevTools (Cmd+Option+I or F12)                               ║
║  4. Go to Application tab → Cookies → circuit.cisco.com               ║
║  5. Find "cisco_brain_id_prod_v2" (or cisco_brain_id_prod)            ║
║  6. Double-click the Value cell and copy it                           ║
║                                                                       ║
║  The value should start with: s%3A                                    ║
║                                                                       ║
╚═══════════════════════════════════════════════════════════════════════╝
""")
    
    cookie = input("\nPaste the cookie value here: ").strip()
    return cookie if cookie.startswith("s%3A") else None


def validate_cookie_format(cookie: str) -> bool:
    """Basic format validation."""
    if not cookie or not cookie.startswith("s%3A"):
        return False
    parts = cookie.split(".")
    return len(parts) == 2 and len(parts[1]) >= 20


def save_cookie_locally(cookie: str):
    """Save cookie to local file."""
    LOCAL_COOKIE_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOCAL_COOKIE_PATH.write_text(cookie)
    print(f"✓ Cookie saved to {LOCAL_COOKIE_PATH}")
    
    # Also save userid
    userid_path = LOCAL_COOKIE_PATH.parent / "userid"
    # Extract username from JWT if possible, otherwise use env
    userid = os.environ.get("USER", "unknown")
    userid_path.write_text(userid)


def sync_to_ec2(cookie: str):
    """Upload cookie to EC2."""
    print(f"\n→ Syncing to EC2 ({EC2_HOST})...")
    
    if not Path(EC2_KEY).exists():
        print(f"✗ SSH key not found at {EC2_KEY}")
        print("  Set EC2_KEY_PATH environment variable")
        return False
    
    try:
        # Write to temp file
        tmp_file = Path("/tmp/circuit_cookie_tmp")
        tmp_file.write_text(cookie)
        
        # SCP to EC2
        subprocess.run([
            "scp", "-i", EC2_KEY, "-o", "StrictHostKeyChecking=no",
            str(tmp_file),
            f"{EC2_USER}@{EC2_HOST}:/tmp/new_cookie"
        ], check=True, capture_output=True)
        
        # Move to final location on EC2
        subprocess.run([
            "ssh", "-i", EC2_KEY, "-o", "StrictHostKeyChecking=no",
            f"{EC2_USER}@{EC2_HOST}",
            f"sudo cp /tmp/new_cookie {EC2_COOKIE_PATH} && sudo chown ec2-user:ec2-user {EC2_COOKIE_PATH}"
        ], check=True, capture_output=True)
        
        tmp_file.unlink()
        print(f"✓ Cookie synced to EC2:{EC2_COOKIE_PATH}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Sync failed: {e}")
        return False


def restart_container():
    """Restart the agent container on EC2."""
    print("\n→ Restarting container...")
    try:
        subprocess.run([
            "ssh", "-i", EC2_KEY, "-o", "StrictHostKeyChecking=no",
            f"{EC2_USER}@{EC2_HOST}",
            "docker restart cx-agent-prod"
        ], check=True, capture_output=True)
        print("✓ Container restarted")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Restart failed: {e}")
        return False


def test_circuit_on_ec2():
    """Test if Circuit is working on EC2."""
    print("\n→ Testing Circuit on EC2...")
    try:
        result = subprocess.run([
            "ssh", "-i", EC2_KEY, "-o", "StrictHostKeyChecking=no",
            f"{EC2_USER}@{EC2_HOST}",
            "curl -s http://localhost:8080/admin/cookie"
        ], check=True, capture_output=True, text=True)
        
        import json
        status = json.loads(result.stdout)
        print(f"  Path: {status.get('path')}")
        print(f"  Valid: {status.get('valid')}")
        print(f"  Message: {status.get('message')}")
        return status.get('valid', False)
    except Exception as e:
        print(f"✗ Test failed: {e}")
        return False


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Extract Circuit cookie and sync to EC2")
    parser.add_argument("--no-sync", action="store_true", help="Don't sync to EC2")
    parser.add_argument("--restart", action="store_true", help="Restart container after sync")
    parser.add_argument("--cookie", help="Provide cookie directly instead of prompting")
    args = parser.parse_args()
    
    print("=" * 60)
    print("Circuit Cookie Extraction & Sync Tool")
    print("=" * 60)
    
    # Try to get cookie
    cookie = args.cookie
    if not cookie:
        # Open Circuit in browser
        print("\n→ Opening Circuit in your browser...")
        subprocess.run(["open", "https://circuit.cisco.com"], capture_output=True)
        time.sleep(2)
        
        # Try AppleScript first (won't work for HttpOnly cookies but worth a try)
        # cookie = get_cookie_from_chrome_applescript()
        # if cookie:
        #     print(f"✓ Got cookie via AppleScript")
        # else:
        cookie = prompt_for_manual_cookie()
    
    if not cookie:
        print("\n✗ No valid cookie provided")
        sys.exit(1)
    
    if not validate_cookie_format(cookie):
        print("\n✗ Invalid cookie format (should start with s%3A)")
        sys.exit(1)
    
    print(f"\n✓ Cookie format valid: {cookie[:25]}...{cookie[-10:]}")
    
    # Save locally
    save_cookie_locally(cookie)
    
    # Sync to EC2
    if not args.no_sync:
        if sync_to_ec2(cookie):
            if args.restart:
                restart_container()
            test_circuit_on_ec2()
    
    print("\n" + "=" * 60)
    print("Done!")


if __name__ == "__main__":
    main()
