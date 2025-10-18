# 🚀 Quick Start Guide - How to Run Amazon Rides

## Starting the System

### Option 1: Start Everything at Once (Easiest)
```bash
cd /Users/shuaib/Desktop/amazonrides1
./start_all.sh
```
This starts:
- Central server (port 3000)
- All 5 drivers (ports 3001-3005)
- All 10 users (ports 3006-3015)

### Option 2: Start Components Separately
```bash
# Start central server first
cd /Users/shuaib/Desktop/amazonrides1
source .venv/bin/activate
python servers/server.py > logs/server.log 2>&1 &

# Start all drivers
./start_all_drivers.sh

# Start all users
./start_all_users.sh
```

## Opening in Browser

### Open All Driver Dashboards
```bash
./open_all_drivers.sh
```
This opens:
- http://localhost:3001 (Driver d1)
- http://localhost:3002 (Driver d2)
- http://localhost:3003 (Driver d3)
- http://localhost:3004 (Driver d4)
- http://localhost:3005 (Driver d5)

### Open All User Pages
```bash
./open_all_users.sh
```
This opens all 10 user pages (ports 3006-3015)

## Stopping the System

### Stop Everything
```bash
./stop.sh
```

### Stop Individual Components
```bash
# Stop only drivers
pkill -f "drivers/driver"

# Stop only users
pkill -f "user/user"

# Stop central server
pkill -f "servers/server"
```

## Checking Status

### See which servers are running
```bash
lsof -i :3000-3015 | grep Python
```

### Check if a specific port is in use
```bash
lsof -i :3000  # Central server
lsof -i :3001  # Driver 1
lsof -i :3006  # User 1
```

## Viewing Logs

### View live server logs
```bash
tail -f logs/server.log
```

### View driver logs
```bash
tail -f logs/driver1.log
tail -f logs/driver2.log
# ... etc
```

### View user logs
```bash
tail -f logs/user1.log
tail -f logs/user2.log
# ... etc
```

## Testing the Queue System

1. **Start everything**:
   ```bash
   ./start_all.sh
   ```

2. **Open browsers**:
   ```bash
   ./open_all_drivers.sh
   ./open_all_users.sh
   ```

3. **Hard refresh all browser tabs** (Cmd+Shift+R on Mac)

4. **Request 8 rides simultaneously** from users u1-u8:
   - Enter pickup location
   - Enter dropoff location
   - Click "Request Ride"

5. **Observe**:
   - First 5 rides → Assigned to drivers immediately
   - Last 3 rides → Queued (pending)
   - After ~20 seconds → Rides complete, queued rides get assigned

## Common Issues

### "Permission denied" when running .sh files
**Solution**: Make them executable first
```bash
chmod +x *.sh
```

### "Port already in use"
**Solution**: Stop existing processes
```bash
./stop.sh
# Wait 2 seconds
./start_all.sh
```

### User/Driver pages show wrong ID or cached content
**Solution**: Hard refresh browser tabs
- Mac: Cmd + Shift + R
- Windows/Linux: Ctrl + Shift + F5

### Database errors
**Solution**: Reset the database
```bash
source .venv/bin/activate
psql -U amazon_user -d amazon_rides -f reset_db.sql
python init_db.py
```

## File Permissions Summary

All these should be executable (already done):
- ✅ `start_all.sh`
- ✅ `start_all_drivers.sh`
- ✅ `start_all_users.sh`
- ✅ `stop.sh`
- ✅ `open_all_drivers.sh`
- ✅ `open_all_users.sh`

## Port Reference

| Service | Port | URL |
|---------|------|-----|
| Central Server | 3000 | http://localhost:3000 |
| Driver 1 | 3001 | http://localhost:3001 |
| Driver 2 | 3002 | http://localhost:3002 |
| Driver 3 | 3003 | http://localhost:3003 |
| Driver 4 | 3004 | http://localhost:3004 |
| Driver 5 | 3005 | http://localhost:3005 |
| User 1 | 3006 | http://localhost:3006 |
| User 2 | 3007 | http://localhost:3007 |
| User 3 | 3008 | http://localhost:3008 |
| User 4 | 3009 | http://localhost:3009 |
| User 5 | 3010 | http://localhost:3010 |
| User 6 | 3011 | http://localhost:3011 |
| User 7 | 3012 | http://localhost:3012 |
| User 8 | 3013 | http://localhost:3013 |
| User 9 | 3014 | http://localhost:3014 |
| User 10 | 3015 | http://localhost:3015 |

---

**Pro Tip**: Keep a terminal open with `tail -f logs/server.log` to see real-time activity!
