# 🚗 Amazon Rides - Complete Setup Guide

## ✅ What Has Been Set Up

### 1. **Database Configuration** ✓
- PostgreSQL database: `amazon_rides`
- Database user: `amazon_user`
- Password: `Shanu@123`
- Tables created: `users`, `drivers`, `rides`
- Sample data loaded:
  - 10 users (u1 to u10)
  - 5 drivers (d1 to d5)

### 2. **Python Environment** ✓
- Virtual environment created: `.venv/`
- Dependencies installed:
  - flask
  - flask-socketio
  - psycopg2-binary
  - python-dotenv

### 3. **Application Files** ✓
- Central server: `servers/server.py`
- 5 Driver clients: `drivers/driver1.py` through `driver5.py`
- 10 User clients: `user/user1.py` through `user10.py`
- HTML UI files in `drivers/public/` and `user/public/`
- Configuration file: `.env`

### 4. **Currently Running** ✓
- ✅ Central Server (port 3000): http://localhost:3000
- ✅ Driver 1 (port 3001): http://localhost:3001
- ✅ User 1 (port 3006): http://localhost:3006

---

## 🚀 How to Start Additional Servers

### Start More Drivers:

```bash
# In separate terminal windows:
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python drivers/driver2.py  # port 3002
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python drivers/driver3.py  # port 3003
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python drivers/driver4.py  # port 3004
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python drivers/driver5.py  # port 3005
```

### Start More Users:

```bash
# In separate terminal windows:
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user2.py   # port 3007
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user3.py   # port 3008
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user4.py   # port 3009
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user5.py   # port 3010
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user6.py   # port 3011
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user7.py   # port 3012
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user8.py   # port 3013
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user9.py   # port 3014
/Users/shuaib/Desktop/amazonrides1/.venv/bin/python user/user10.py  # port 3015
```

---

## 🌐 Access URLs

### Central Server
- http://localhost:3000 (backend only, no UI)

### Driver Interfaces
- Driver 1: http://localhost:3001
- Driver 2: http://localhost:3002
- Driver 3: http://localhost:3003
- Driver 4: http://localhost:3004
- Driver 5: http://localhost:3005

### User Interfaces
- User 1: http://localhost:3006
- User 2: http://localhost:3007
- User 3: http://localhost:3008
- User 4: http://localhost:3009
- User 5: http://localhost:3010
- User 6: http://localhost:3011
- User 7: http://localhost:3012
- User 8: http://localhost:3013
- User 9: http://localhost:3014
- User 10: http://localhost:3015

---

## 🧪 Testing the Application

### Step 1: Open Browser Tabs
1. Open http://localhost:3001 (Driver 1)
2. Open http://localhost:3006 (User 1)

### Step 2: Request a Ride (User)
1. Go to User 1's page
2. Fill in:
   - **Pick Up Location**: Koramangala
   - **Drop Off Location**: Indiranagar
   - **Contact Number**: 9876543210
3. Click **Book Now**

### Step 3: Accept Ride (Driver)
1. Go to Driver 1's page
2. You should see a ride request notification
3. Click **Accept Ride**

### Step 4: Observe the Flow
- User sees driver details and OTP
- Driver sees user assignment
- After 10 seconds: Driver "reaches" user
- After 20 seconds: Ride completes
- Driver becomes available again

### Step 5: Test Queuing
1. Start all 5 drivers
2. Request 6 or more rides simultaneously
3. The 6th ride will be queued
4. When a driver completes a ride, they'll automatically get the queued ride

---

## 📊 Database Queries

### Check Users
```bash
psql -U amazon_user -d amazon_rides -c "SELECT * FROM users;"
```

### Check Drivers
```bash
psql -U amazon_user -d amazon_rides -c "SELECT * FROM drivers;"
```

### Check Rides
```bash
psql -U amazon_user -d amazon_rides -c "SELECT * FROM rides;"
```

### Check Active Rides
```bash
psql -U amazon_user -d amazon_rides -c "SELECT * FROM rides WHERE status = 'accepted';"
```

### Check Ride History
```bash
psql -U amazon_user -d amazon_rides -c "SELECT * FROM rides WHERE status = 'completed' ORDER BY created_at DESC;"
```

---

## 🛠️ Troubleshooting

### If a port is already in use:
```bash
# Kill process on specific port
lsof -ti:3000 | xargs kill -9  # For port 3000
lsof -ti:3001 | xargs kill -9  # For port 3001
# etc.
```

### Stop All Servers:
```bash
./stop.sh
```

Or manually:
```bash
pkill -f "servers/server.py"
pkill -f "drivers/driver"
pkill -f "user/user"
```

### Reset Database:
```bash
psql -U postgres -d amazon_rides -c "TRUNCATE TABLE rides, drivers, users RESTART IDENTITY CASCADE;"
psql -U postgres -d amazon_rides -f db_setup.sql
```

### Check Server Status:
```bash
ps aux | grep python
```

### View Logs:
```bash
# If you ran servers in background
ls -la logs/
```

---

## 📝 Features Implemented

✅ Real-time communication using Flask-SocketIO  
✅ PostgreSQL database persistence  
✅ Automatic ride queuing when all drivers are busy  
✅ OTP generation for ride verification  
✅ Driver availability management  
✅ Ride status tracking (pending → accepted → reached → completed)  
✅ Modern UI with Tailwind CSS  
✅ Leaflet maps integration  
✅ Multiple concurrent users and drivers  
✅ Automatic driver reassignment after ride completion  

---

## 🎯 Next Steps

1. **Start more drivers and users** to test concurrent rides
2. **Test the queueing system** by requesting more rides than available drivers
3. **Monitor the database** to see real-time updates
4. **Customize the UI** in the HTML files
5. **Adjust timing** in `servers/server.py` (currently 10s to reach, 20s to complete)

---

## 💡 Tips

- Keep the central server (port 3000) running at all times
- Each driver and user needs their own terminal/browser tab
- The UI is responsive and works on mobile browsers too
- Check PostgreSQL is running: `pg_isready`
- Use Chrome DevTools to see WebSocket connections
- The app uses `--no-pager` for database queries to avoid terminal issues

---

## 📞 Support

For issues:
1. Check if PostgreSQL is running
2. Verify `.env` file has correct credentials
3. Ensure no port conflicts
4. Check terminal output for error messages
5. Verify database tables exist: `psql -U amazon_user -d amazon_rides -c "\dt"`

---

**Enjoy testing your Amazon Rides application! 🚗💨**
