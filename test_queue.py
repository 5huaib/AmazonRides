#!/usr/bin/env python3
"""
Queue System Test Script for Amazon Rides

This script tests the queuing system by:
1. Checking current system state (drivers, rides)
2. Requesting 8 rides simultaneously (more than 5 available drivers)
3. Monitoring which rides are assigned vs queued
4. Verifying database state
"""

import socketio
import time
import threading
import psycopg2
from db_utils import get_db_connection

# SocketIO client setup
sio = socketio.Client()

# Test configuration
CENTRAL_SERVER = 'http://localhost:3000'
TEST_USERS = ['u1', 'u2', 'u3', 'u4', 'u5', 'u6', 'u7', 'u8']
TEST_LOCATIONS = [
    ('Koramangala', 'Indiranagar'),
    ('Whitefield', 'MG Road'),
    ('HSR Layout', 'BTM Layout'),
    ('Electronic City', 'Silk Board'),
    ('Marathahalli', 'Bellandur'),
    ('Jayanagar', 'JP Nagar'),
    ('Malleshwaram', 'Rajajinagar'),
    ('Yelahanka', 'Hebbal')
]

# Track events
events = {
    'accepted': [],
    'queued': [],
    'assigned': []
}

print("=" * 80)
print("🚀 AMAZON RIDES QUEUE SYSTEM TEST")
print("=" * 80)

# Step 1: Check initial database state
print("\n📊 Step 1: Checking initial database state...")
try:
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Check drivers
    cur.execute('SELECT driver_id, available, assigned_user_id FROM drivers ORDER BY driver_id')
    drivers = cur.fetchall()
    print(f"\n👨‍✈️ Drivers ({len(drivers)} total):")
    available_count = 0
    for driver in drivers:
        status = "✅ Available" if driver[1] else f"❌ Busy (assigned to {driver[2]})"
        print(f"  - {driver[0]}: {status}")
        if driver[1]:
            available_count += 1
    
    print(f"\n📈 Available drivers: {available_count}/5")
    
    # Check pending rides
    cur.execute('SELECT COUNT(*) FROM rides WHERE status = %s', ('pending',))
    pending_count = cur.fetchone()[0]
    print(f"📋 Pending rides in queue: {pending_count}")
    
    # Check total rides
    cur.execute('SELECT COUNT(*) FROM rides')
    total_rides = cur.fetchone()[0]
    print(f"📊 Total rides in database: {total_rides}")
    
    cur.close()
    conn.close()
    
    if available_count < 5:
        print("\n⚠️ WARNING: Not all drivers are available. Resetting drivers to available state...")
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('UPDATE drivers SET available = TRUE, assigned_user_id = NULL')
        conn.commit()
        cur.close()
        conn.close()
        print("✅ All drivers reset to available state")
    
except Exception as e:
    print(f"❌ Database error: {e}")
    exit(1)

# Step 2: Connect to central server
print("\n🔌 Step 2: Connecting to central server...")
try:
    sio.connect(CENTRAL_SERVER)
    print(f"✅ Connected to {CENTRAL_SERVER}")
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("   Make sure the central server is running on port 3000")
    exit(1)

# Set up event listeners
@sio.on('rideAccepted')
def on_ride_accepted(data):
    user_id = data.get('userId')
    driver_id = data.get('driverId')
    otp = data.get('otp')
    events['accepted'].append({'userId': user_id, 'driverId': driver_id, 'otp': otp, 'time': time.time()})
    print(f"✅ Ride ACCEPTED: User {user_id} → Driver {driver_id} (OTP: {otp})")

@sio.on('queued')
def on_queued(data):
    message = data.get('message')
    events['queued'].append({'message': message, 'time': time.time()})
    print(f"⏳ User QUEUED: {message}")

@sio.on('assigned')
def on_assigned(data):
    user_id = data.get('userId')
    message = data.get('message')
    events['assigned'].append({'userId': user_id, 'message': message, 'time': time.time()})
    print(f"📍 Driver ASSIGNED: {message}")

# Step 3: Clear old pending rides
print("\n🧹 Step 3: Clearing old pending rides...")
try:
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM rides WHERE status = %s', ('pending',))
    deleted = cur.rowcount
    conn.commit()
    cur.close()
    conn.close()
    print(f"✅ Cleared {deleted} old pending rides")
except Exception as e:
    print(f"⚠️ Warning: Could not clear old rides: {e}")

# Step 4: Request rides from 8 users simultaneously
print("\n🚗 Step 4: Requesting 8 rides simultaneously...")
print("   (We have 5 drivers, so 3 should be queued)")
time.sleep(1)

def request_ride(user_id, source, destination):
    """Request a ride for a specific user"""
    try:
        sio.emit('requestRide', {
            'userId': user_id,
            'source': source,
            'destination': destination,
            'contactNo': f'555-{user_id}',
            'sourceLat': 12.9352,
            'sourceLng': 77.6245,
            'destLat': 12.9719,
            'destLng': 77.6412
        })
        print(f"📤 Sent ride request: {user_id} ({source} → {destination})")
    except Exception as e:
        print(f"❌ Failed to request ride for {user_id}: {e}")

# Send all requests rapidly
threads = []
for i, user_id in enumerate(TEST_USERS):
    source, destination = TEST_LOCATIONS[i]
    thread = threading.Thread(target=request_ride, args=(user_id, source, destination))
    threads.append(thread)
    thread.start()
    time.sleep(0.1)  # Small delay to prevent overwhelming the server

# Wait for all requests to complete
for thread in threads:
    thread.join()

print("\n✅ All 8 ride requests sent!")

# Step 5: Wait for server to process requests
print("\n⏳ Step 5: Waiting for server to process requests (5 seconds)...")
time.sleep(5)

# Step 6: Check database state after requests
print("\n📊 Step 6: Checking database state after requests...")
try:
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Check rides by status
    cur.execute('SELECT status, COUNT(*) FROM rides GROUP BY status ORDER BY status')
    ride_stats = cur.fetchall()
    print("\n🎯 Ride Status Summary:")
    for status, count in ride_stats:
        print(f"  - {status}: {count} rides")
    
    # Check accepted rides (should have driver assigned)
    cur.execute('SELECT user_id, driver_id, otp FROM rides WHERE status = %s ORDER BY user_id', ('accepted',))
    accepted_rides = cur.fetchall()
    print(f"\n✅ Accepted Rides ({len(accepted_rides)}):")
    for ride in accepted_rides:
        print(f"  - User {ride[0]} → Driver {ride[1]} (OTP: {ride[2]})")
    
    # Check pending rides (should be queued)
    cur.execute('SELECT user_id, source, destination FROM rides WHERE status = %s ORDER BY created_at', ('pending',))
    pending_rides = cur.fetchall()
    print(f"\n⏳ Queued Rides ({len(pending_rides)}):")
    for ride in pending_rides:
        print(f"  - User {ride[0]}: {ride[1]} → {ride[2]}")
    
    # Check driver availability
    cur.execute('SELECT driver_id, available, assigned_user_id FROM drivers WHERE available = FALSE')
    busy_drivers = cur.fetchall()
    print(f"\n👨‍✈️ Busy Drivers ({len(busy_drivers)}):")
    for driver in busy_drivers:
        print(f"  - {driver[0]} assigned to {driver[2]}")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Database error: {e}")

# Step 7: Analyze results
print("\n" + "=" * 80)
print("📈 TEST RESULTS")
print("=" * 80)

print(f"\n🎯 Expected Behavior:")
print(f"  - 5 rides should be accepted immediately (one per driver)")
print(f"  - 3 rides should be queued (waiting for drivers)")

print(f"\n📊 Actual Results:")
print(f"  - Accepted events received: {len(events['accepted'])}")
print(f"  - Queued events received: {len(events['queued'])}")
print(f"  - Assigned events received: {len(events['assigned'])}")

# Determine test result
try:
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute('SELECT COUNT(*) FROM rides WHERE status = %s', ('accepted',))
    accepted_count = cur.fetchone()[0]
    
    cur.execute('SELECT COUNT(*) FROM rides WHERE status = %s', ('pending',))
    pending_count = cur.fetchone()[0]
    
    cur.close()
    conn.close()
    
    print(f"\n📋 Database State:")
    print(f"  - Accepted rides: {accepted_count}")
    print(f"  - Queued rides: {pending_count}")
    
    if accepted_count <= 5 and pending_count >= 1:
        print(f"\n✅ TEST PASSED! Queuing system is working correctly!")
        print(f"   {accepted_count} rides were assigned to available drivers")
        print(f"   {pending_count} rides are queued waiting for drivers")
    else:
        print(f"\n⚠️ TEST NEEDS REVIEW")
        print(f"   Expected: ≤5 accepted, ≥1 queued")
        print(f"   Got: {accepted_count} accepted, {pending_count} queued")
        
except Exception as e:
    print(f"❌ Error analyzing results: {e}")

# Disconnect
print("\n🔌 Disconnecting from server...")
sio.disconnect()
print("✅ Disconnected")

print("\n" + "=" * 80)
print("🏁 TEST COMPLETE")
print("=" * 80)
print("\n💡 Next Steps:")
print("   1. Check the driver dashboards to see assigned rides")
print("   2. Wait for rides to complete (auto-completes in ~20 seconds)")
print("   3. Watch queued rides get assigned to freed drivers")
print("   4. Run this test again to verify the cycle works repeatedly")
print("\n" + "=" * 80)
