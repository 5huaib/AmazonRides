#!/usr/bin/env python3
"""
Test script to verify database connection and check data
"""

import sys
sys.path.append('/Users/shuaib/Desktop/amazonrides1')

from db_utils import get_db_connection, execute_query

def test_connection():
    """Test database connection"""
    print("🔍 Testing database connection...")
    conn = get_db_connection()
    if conn:
        print("✅ Database connection successful!")
        conn.close()
        return True
    else:
        print("❌ Database connection failed!")
        return False

def test_users():
    """Test users table"""
    print("\n👥 Checking users table...")
    users = execute_query("SELECT * FROM users", fetch=True)
    if users:
        print(f"✅ Found {len(users)} users:")
        for user in users[:3]:  # Show first 3
            print(f"   - {user['user_id']}: {user['name']}")
        if len(users) > 3:
            print(f"   ... and {len(users) - 3} more")
    else:
        print("❌ No users found or query failed")

def test_drivers():
    """Test drivers table"""
    print("\n🚗 Checking drivers table...")
    drivers = execute_query("SELECT * FROM drivers", fetch=True)
    if drivers:
        print(f"✅ Found {len(drivers)} drivers:")
        for driver in drivers:
            status = "Available" if driver['available'] else "Busy"
            print(f"   - {driver['driver_id']}: {driver['name']} ({status})")
    else:
        print("❌ No drivers found or query failed")

def test_rides():
    """Test rides table"""
    print("\n📍 Checking rides table...")
    rides = execute_query("SELECT * FROM rides ORDER BY created_at DESC LIMIT 5", fetch=True)
    if rides is not None:
        if len(rides) > 0:
            print(f"✅ Found {len(rides)} recent rides:")
            for ride in rides:
                print(f"   - Ride #{ride['id']}: {ride['user_id']} → {ride['driver_id'] or 'Unassigned'} [{ride['status']}]")
        else:
            print("ℹ️  No rides yet (this is normal for a fresh setup)")
    else:
        print("❌ Query failed")

def main():
    print("=" * 50)
    print("🚗 Amazon Rides - Database Test")
    print("=" * 50)
    
    if not test_connection():
        print("\n❌ Cannot proceed without database connection")
        print("\nPlease check:")
        print("1. PostgreSQL is running")
        print("2. Database 'amazon_rides' exists")
        print("3. User 'amazon_user' has access")
        print("4. .env file has correct credentials")
        return
    
    test_users()
    test_drivers()
    test_rides()
    
    print("\n" + "=" * 50)
    print("✅ Database test complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()
