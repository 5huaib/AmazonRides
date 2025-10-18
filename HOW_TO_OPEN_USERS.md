# 🚀 Opening All Users (u1 to u10) on Different Ports

> **⚠️ IMPORTANT**: After starting servers, **REFRESH ALL BROWSER TABS** (press F5 or Cmd+R) to load the latest code with proper user/driver IDs!

## 📋 Port Mapping for All Users

| User | Port | URL |
|------|------|-----|
| User 1 (u1) | 3006 | http://localhost:3006 |
| User 2 (u2) | 3007 | http://localhost:3007 |
| User 3 (u3) | 3008 | http://localhost:3008 |
| User 4 (u4) | 3009 | http://localhost:3009 |
| User 5 (u5) | 3010 | http://localhost:3010 |
| User 6 (u6) | 3011 | http://localhost:3011 |
| User 7 (u7) | 3012 | http://localhost:3012 |
| User 8 (u8) | 3013 | http://localhost:3013 |
| User 9 (u9) | 3014 | http://localhost:3014 |
| User 10 (u10) | 3015 | http://localhost:3015 |

---

## 🎯 Method 1: Start All Users at Once (Recommended)

Run this single command to start all 10 users:

```bash
./start_all_users.sh
```

This will start all users in the background and give you all the URLs to open.

---

## 🎯 Method 2: Start Individual Users

Open **separate terminal windows/tabs** and run:

### Terminal 1 - User 1:
```bash
.venv/bin/python user/user1.py
```

### Terminal 2 - User 2:
```bash
.venv/bin/python user/user2.py
```

### Terminal 3 - User 3:
```bash
.venv/bin/python user/user3.py
```

### Terminal 4 - User 4:
```bash
.venv/bin/python user/user4.py
```

### Terminal 5 - User 5:
```bash
.venv/bin/python user/user5.py
```

### Terminal 6 - User 6:
```bash
.venv/bin/python user/user6.py
```

### Terminal 7 - User 7:
```bash
.venv/bin/python user/user7.py
```

### Terminal 8 - User 8:
```bash
.venv/bin/python user/user8.py
```

### Terminal 9 - User 9:
```bash
.venv/bin/python user/user9.py
```

### Terminal 10 - User 10:
```bash
.venv/bin/python user/user10.py
```

---

## 🌐 Opening in Browser

### Option A: Manual (Copy-paste each URL)
Open your browser and paste these URLs in **separate tabs**:

```
http://localhost:3006
http://localhost:3007
http://localhost:3008
http://localhost:3009
http://localhost:3010
http://localhost:3011
http://localhost:3012
http://localhost:3013
http://localhost:3014
http://localhost:3015
```

### Option B: Use the Open All Script
```bash
./open_all_users.sh
```

This will automatically open all 10 user URLs in your default browser!

---

## 🛑 How to Stop All Users

```bash
pkill -f "user/user"
```

Or use the stop script:
```bash
./stop.sh
```

---

## 💡 Pro Tips

1. **Background Mode**: The `start_all_users.sh` script runs users in background, so you can close terminals
2. **Check Status**: See which users are running:
   ```bash
   ps aux | grep "user/user" | grep -v grep
   ```
3. **Logs**: If using background mode, check logs in `logs/` directory
4. **Test One First**: Start user1 first to make sure everything works, then start the rest

---

## 🧪 Quick Test Scenario

1. Start all 10 users
2. Start all 5 drivers
3. Open all URLs in browser tabs
4. Request rides from multiple users simultaneously
5. Watch drivers accept and manage rides
6. See the queuing system work when more than 5 rides are requested!

---

## 🎨 Browser Tab Organization Tip

Organize your browser tabs like this:
- **Group 1**: Central monitoring (if you add one)
- **Group 2**: All 5 drivers (ports 3001-3005)
- **Group 3**: All 10 users (ports 3006-3015)

Use browser tab groups to keep them organized!
