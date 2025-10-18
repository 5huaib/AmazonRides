import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'dbname': os.getenv('DB_NAME', 'amazon_rides'),
    'user': os.getenv('DB_USER', 'amazon_user'),
    'password': os.getenv('DB_PASSWORD', 'Shanu@123'),
    'port': int(os.getenv('DB_PORT', '5432'))
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def init_db():
    """Initialize database with schema"""
    conn = get_db_connection()
    if not conn:
        return
    
    cur = conn.cursor()
    
    try:
        with open('schema.sql', 'r') as f:
            cur.execute(f.read())
        
        conn.commit()
        print("Database initialized successfully!")
    except Exception as e:
        print(f"Error initializing database: {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()

def execute_query(query, params=None, fetch=False):
    """Execute a database query"""
    conn = get_db_connection()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute(query, params)
        
        if fetch:
            result = cursor.fetchall()
            conn.close()
            return result
        else:
            conn.commit()
            conn.close()
            return True
    except Exception as e:
        print(f"Query execution error: {e}")
        if conn:
            conn.rollback()
            conn.close()
        return None

def get_available_driver():
    """Get an available driver who is not assigned"""
    query = "SELECT * FROM drivers WHERE available = TRUE AND assigned_user_id IS NULL LIMIT 1"
    result = execute_query(query, fetch=True)
    return result[0] if result else None

def assign_driver_to_user(driver_id, user_id):
    """Assign a driver to a user"""
    query = "UPDATE drivers SET available = FALSE, assigned_user_id = %s WHERE driver_id = %s"
    return execute_query(query, (user_id, driver_id))

def free_driver(driver_id):
    """Free up a driver after completing a ride"""
    query = "UPDATE drivers SET available = TRUE, assigned_user_id = NULL WHERE driver_id = %s"
    return execute_query(query, (driver_id,))

def create_ride(user_id, source, destination, source_lat, source_lng, dest_lat, dest_lng, contact_no, otp):
    """Create a new ride request"""
    query = """
        INSERT INTO rides (user_id, source, destination, source_lat, source_lng, dest_lat, dest_lng, contact_no, otp, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'pending')
        RETURNING id
    """
    conn = get_db_connection()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute(query, (user_id, source, destination, source_lat, source_lng, dest_lat, dest_lng, contact_no, otp))
        result = cursor.fetchone()
        conn.commit()
        ride_id = result['id'] if result else None
        conn.close()
        return ride_id
    except Exception as e:
        print(f"Create ride error: {e}")
        if conn:
            conn.rollback()
            conn.close()
        return None

def update_ride_status(ride_id, status, driver_id=None):
    """Update the status of a ride"""
    if driver_id:
        query = "UPDATE rides SET status = %s, driver_id = %s WHERE id = %s"
        return execute_query(query, (status, driver_id, ride_id))
    else:
        query = "UPDATE rides SET status = %s WHERE id = %s"
        return execute_query(query, (status, ride_id))

def get_ride_by_id(ride_id):
    """Get ride details by ride ID"""
    query = "SELECT * FROM rides WHERE id = %s"
    result = execute_query(query, (ride_id,), fetch=True)
    return result[0] if result else None

def get_pending_rides():
    """Get all pending rides"""
    query = "SELECT * FROM rides WHERE status = 'pending' ORDER BY created_at ASC"
    return execute_query(query, fetch=True)

def get_driver_current_ride(driver_id):
    """Get the current ride assigned to a driver"""
    query = """
        SELECT * FROM rides 
        WHERE driver_id = %s AND status IN ('accepted', 'reached') 
        ORDER BY created_at DESC LIMIT 1
    """
    result = execute_query(query, (driver_id,), fetch=True)
    return result[0] if result else None

def get_user_active_ride(user_id):
    """Get the active ride for a user"""
    query = """
        SELECT * FROM rides 
        WHERE user_id = %s AND status IN ('pending', 'accepted', 'reached') 
        ORDER BY created_at DESC LIMIT 1
    """
    result = execute_query(query, (user_id,), fetch=True)
    return result[0] if result else None

if __name__ == "__main__":
    init_db()
