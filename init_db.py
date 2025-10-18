#!/usr/bin/env python3
"""
Initialize database by running schema.sql
Run this with: python init_db.py
"""

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

load_dotenv()

# Connect as superuser first to create database if needed
def setup_database():
    try:
        # Connect to postgres database first
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database='postgres',
            user=os.getenv('DB_USER', 'amazon_user'),
            password=os.getenv('DB_PASSWORD', 'Shanu@123'),
            port=os.getenv('DB_PORT', '5432')
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
        
        # Check if database exists
        cur.execute("SELECT 1 FROM pg_database WHERE datname = 'amazon_rides'")
        exists = cur.fetchone()
        
        if not exists:
            cur.execute("CREATE DATABASE amazon_rides")
            print("✅ Database 'amazon_rides' created")
        else:
            print("ℹ️  Database 'amazon_rides' already exists")
        
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"Note: {e}")
        print("Continuing with existing database...")

def init_schema():
    """Initialize database schema"""
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database=os.getenv('DB_NAME', 'amazon_rides'),
            user=os.getenv('DB_USER', 'amazon_user'),
            password=os.getenv('DB_PASSWORD', 'Shanu@123'),
            port=os.getenv('DB_PORT', '5432')
        )
        cur = conn.cursor()
        
        # Read and execute schema
        with open('schema.sql', 'r') as f:
            schema = f.read()
        
        cur.execute(schema)
        conn.commit()
        print("✅ Schema created successfully")
        
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Error creating schema: {e}")
        return False
    
    return True

def main():
    print("=" * 50)
    print("🚗 Amazon Rides - Database Initialization")
    print("=" * 50)
    print()
    
    setup_database()
    
    if init_schema():
        print()
        print("=" * 50)
        print("✅ Database initialization complete!")
        print("=" * 50)
        print()
        print("Next steps:")
        print("1. Run: python servers/server.py")
        print("2. Run: python drivers/driver1.py")
        print("3. Run: python user/user1.py")
    else:
        print()
        print("=" * 50)
        print("❌ Database initialization failed")
        print("=" * 50)

if __name__ == "__main__":
    main()
