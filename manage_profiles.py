#!/usr/bin/env python3
"""
Database Connection Profile Manager
Manage database connection profiles for the IT Dashboard application.
"""

import sys
import os
sys.path.append('.')

from config import DATABASE_PROFILES, ACTIVE_PROFILE

def list_profiles():
    """List all available database profiles"""
    print("📋 Available Database Connection Profiles:")
    print("=" * 50)
    for name, config in DATABASE_PROFILES.items():
        status = " (ACTIVE)" if name == ACTIVE_PROFILE else ""
        print(f"• {name}{status}")
        if config["type"] == "sqlite":
            print(f"  Type: SQLite")
            print(f"  Path: {config['path']}")
        elif config["type"] == "mssql":
            print(f"  Type: MSSQL")
            print(f"  Server: {config['config']['server']}")
            print(f"  Database: {config['config']['database']}")
        print()

def switch_profile(profile_name):
    """Switch active profile"""
    if profile_name not in DATABASE_PROFILES:
        print(f"❌ Profile '{profile_name}' not found!")
        return False

    # Update config.py
    config_path = "config.py"
    with open(config_path, 'r') as f:
        content = f.read()

    old_line = f'ACTIVE_PROFILE = "{ACTIVE_PROFILE}"'
    new_line = f'ACTIVE_PROFILE = "{profile_name}"'

    if old_line in content:
        content = content.replace(old_line, new_line)
        with open(config_path, 'w') as f:
            f.write(content)
        print(f"✅ Switched to profile: {profile_name}")
        return True
    else:
        print("❌ Could not update active profile")
        return False

def test_connection(profile_name=None):
    """Test database connection for a profile"""
    test_profile = profile_name or ACTIVE_PROFILE

    if test_profile not in DATABASE_PROFILES:
        print(f"❌ Profile '{test_profile}' not found!")
        return

    try:
        profile = DATABASE_PROFILES[test_profile]
        if profile["type"] == "sqlite":
            import sqlite3
            conn = sqlite3.connect(profile["path"])
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = cursor.fetchall()
            print(f"✅ SQLite connection successful!")
            print(f"   Tables found: {len(tables)}")
            conn.close()
        else:
            print("❌ MSSQL testing not implemented yet")
    except Exception as e:
        print(f"❌ Connection test failed: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python manage_profiles.py <command> [args]")
        print("Commands:")
        print("  list                    - List all profiles")
        print("  switch <profile>        - Switch active profile")
        print("  test [profile]          - Test connection (default: active profile)")
        return

    command = sys.argv[1]

    if command == "list":
        list_profiles()
    elif command == "switch" and len(sys.argv) > 2:
        switch_profile(sys.argv[2])
    elif command == "test":
        profile = sys.argv[2] if len(sys.argv) > 2 else None
        test_connection(profile)
    else:
        print("❌ Invalid command or arguments")

if __name__ == "__main__":
    main()