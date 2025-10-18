from flask import Flask, request
from flask_socketio import SocketIO, emit, join_room, leave_room
import psycopg2
import os
from threading import Timer
import random
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# DB Config
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'dbname': os.getenv('DB_NAME', 'amazon_rides'),
    'user': os.getenv('DB_USER', 'amazon_user'),
    'password': os.getenv('DB_PASSWORD', 'Shanu@123'),
    'port': int(os.getenv('DB_PORT', '5432'))
}

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

def generate_otp():
    return str(random.randint(100000, 999999))

@socketio.on('userConnect')
def handle_user_connect(user_id):
    join_room(f'user_{user_id}')
    print(f'User {user_id} connected and joined room user_{user_id}')

@socketio.on('driverConnect')
def handle_driver_connect(driver_id):
    join_room('drivers')  # All drivers join the 'drivers' room
    join_room(f'driver_{driver_id}')  # Each driver also has their own room
    print(f'Driver {driver_id} connected and joined drivers room')

@socketio.on('requestRide')
def handle_request_ride(data):
    user_id = data.get('userId')
    source = data.get('source', 'Koramangala')
    destination = data.get('destination', 'Indiranagar')
    contact_no = data.get('contactNo', '1234567890')
    source_lat = data.get('sourceLat', 12.9352)
    source_lng = data.get('sourceLng', 77.6245)
    dest_lat = data.get('destLat', 12.9719)
    dest_lng = data.get('destLng', 77.6412)
    
    print(f'Ride request from {user_id}')

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO rides (user_id, source, destination, contact_no, source_lat, source_lng, dest_lat, dest_lng) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)',
                (user_id, source, destination, contact_no, source_lat, source_lng, dest_lat, dest_lng))
    conn.commit()
    cur.close()
    conn.close()

    available_drivers = get_available_drivers()
    if available_drivers:
        # Emit ride request to all drivers in the 'drivers' room
        socketio.emit('rideRequest', {
            'userId': user_id, 
            'source': source, 
            'destination': destination
        }, room='drivers')
        print(f'Ride request sent to {len(available_drivers)} available drivers')
    else:
        # Notify the specific user that they are queued
        socketio.emit('queued', {
            'message': 'You are queued. No drivers available.'
        }, room=f'user_{user_id}')
        print(f'User {user_id} queued - no drivers available')

@socketio.on('acceptRide')
def handle_accept_ride(data):
    driver_id = data['driverId']
    user_id = data['userId']
    print(f'Driver {driver_id} accepted ride for user {user_id}')
    
    otp = assign_driver_to_ride(driver_id, user_id)
    if otp:
        # Send acceptance to the specific user
        socketio.emit('rideAccepted', {
            'driverId': driver_id, 
            'message': f'Driver {driver_id} accepted your ride. OTP: {otp}', 
            'userId': user_id, 
            'otp': otp
        }, room=f'user_{user_id}')
        
        # Send assignment confirmation to the specific driver
        socketio.emit('assigned', {
            'userId': user_id, 
            'message': f'Assigned to user {user_id}.'
        }, room=f'driver_{driver_id}')
        
        print(f'Ride assigned: Driver {driver_id} → User {user_id} (OTP: {otp})')
        
        # Simulate ride progression (80 seconds total for presentation)
        # Stage 1: Driver en route to pickup (20 seconds)
        Timer(20, lambda: socketio.emit('reachedUser', {
            'userId': user_id, 
            'driverId': driver_id, 
            'message': f'Driver {driver_id} has reached pickup location. Please board the vehicle.'
        }, room=f'user_{user_id}')).start()
        
        # Stage 2: Ride in progress (40 seconds after pickup)
        Timer(40, lambda: socketio.emit('rideInProgress', {
            'userId': user_id,
            'driverId': driver_id,
            'message': f'Ride in progress. Heading to destination.'
        }, room=f'user_{user_id}')).start()
        
        # Stage 3: Approaching destination (60 seconds)
        Timer(60, lambda: socketio.emit('approaching', {
            'userId': user_id,
            'driverId': driver_id,
            'message': f'Approaching destination. Almost there!'
        }, room=f'user_{user_id}')).start()
        
        # Stage 4: Ride complete (80 seconds total)
        Timer(80, lambda: complete_ride_and_assign_next(driver_id, user_id)).start()

def complete_ride_and_assign_next(driver_id, user_id):
    completed_user_id = complete_ride(driver_id)
    if completed_user_id:
        socketio.emit('rideComplete', {
            'userId': completed_user_id, 
            'driverId': driver_id, 
            'message': 'Ride completed successfully!'
        }, room=f'user_{completed_user_id}')
        
        print(f'Ride completed: Driver {driver_id} - User {completed_user_id}')
        
        next_user_id = get_next_queued_ride()
        if next_user_id:
            otp = assign_driver_to_ride(driver_id, next_user_id)
            socketio.emit('rideAccepted', {
                'driverId': driver_id, 
                'message': f'Driver {driver_id} assigned from queue. OTP: {otp}', 
                'userId': next_user_id, 
                'otp': otp
            }, room=f'user_{next_user_id}')
            
            socketio.emit('assigned', {
                'userId': next_user_id, 
                'message': f'Assigned to queued user {next_user_id}.'
            }, room=f'driver_{driver_id}')
            
            print(f'Queue assignment: Driver {driver_id} → User {next_user_id} (OTP: {otp})')
            
            # Simulate ride progression for queued ride (80 seconds total)
            Timer(20, lambda: socketio.emit('reachedUser', {
                'userId': next_user_id, 
                'driverId': driver_id, 
                'message': f'Driver {driver_id} has reached pickup location. Please board the vehicle.'
            }, room=f'user_{next_user_id}')).start()
            
            Timer(40, lambda: socketio.emit('rideInProgress', {
                'userId': next_user_id,
                'driverId': driver_id,
                'message': f'Ride in progress. Heading to destination.'
            }, room=f'user_{next_user_id}')).start()
            
            Timer(60, lambda: socketio.emit('approaching', {
                'userId': next_user_id,
                'driverId': driver_id,
                'message': f'Approaching destination. Almost there!'
            }, room=f'user_{next_user_id}')).start()
            
            Timer(80, lambda: complete_ride_and_assign_next(driver_id, next_user_id)).start()
        else:
            print(f'Driver {driver_id} is now available - no queued rides')

def get_available_drivers():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT driver_id FROM drivers WHERE available = TRUE')
    drivers = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    return drivers

def assign_driver_to_ride(driver_id, user_id):
    otp = generate_otp()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE drivers SET available = FALSE, assigned_user_id = %s WHERE driver_id = %s', (user_id, driver_id))
    cur.execute('UPDATE rides SET driver_id = %s, status = %s, otp = %s WHERE user_id = %s AND status = %s', (driver_id, 'accepted', otp, user_id, 'pending'))
    conn.commit()
    cur.close()
    conn.close()
    return otp

def complete_ride(driver_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT user_id FROM rides WHERE driver_id = %s AND status = %s', (driver_id, 'accepted'))
    row = cur.fetchone()
    if row:
        user_id = row[0]
        cur.execute('UPDATE rides SET status = %s WHERE driver_id = %s AND status = %s', ('completed', driver_id, 'accepted'))
        cur.execute('UPDATE drivers SET available = TRUE, assigned_user_id = NULL WHERE driver_id = %s', (driver_id,))
        conn.commit()
        cur.close()
        conn.close()
        return user_id
    cur.close()
    conn.close()
    return None

def get_next_queued_ride():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT user_id FROM rides WHERE status = %s ORDER BY created_at ASC LIMIT 1', ('pending',))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row[0] if row else None

if __name__ == '__main__':
    print("Starting Amazon Rides Central Server on port 3000...")
    socketio.run(app, host='0.0.0.0', port=3000, debug=False)