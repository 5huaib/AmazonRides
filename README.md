# Amazon Rides - Ride Sharing Application

A real-time ride-sharing application built with Flask, SocketIO, and PostgreSQL.

## Features

- Real-time ride matching between users and drivers
- Queue system for pending rides
- OTP verification for ride confirmation
- PostgreSQL database for data persistence
- Multiple user and driver support

## Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

## Setup Instructions

### 1. PostgreSQL Database Setup

First, create the PostgreSQL database and user:

```bash
# Login to PostgreSQL
psql postgres

# Create database and user
CREATE DATABASE amazon_rides;
CREATE USER amazon_user WITH PASSWORD 'Shanu@123';
GRANT ALL PRIVILEGES ON DATABASE amazon_rides TO amazon_user;

# Connect to the database
\c amazon_rides

# Grant schema privileges
GRANT ALL ON SCHEMA public TO amazon_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO amazon_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO amazon_user;

# Exit PostgreSQL
\q
```

### 2. Environment Setup

The `.env` file is already configured with:
```
DB_HOST=localhost
DB_NAME=amazon_rides
DB_USER=amazon_user
DB_PASSWORD=Shanu@123
DB_PORT=5432
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install flask flask-socketio psycopg2-binary python-dotenv
```

### 4. Initialize Database

Run the database initialization script:

```bash
python db_utils.py
```

This will create the tables and insert sample data for:
- 10 users (u1 to u10)
- 5 drivers (d1 to d5)

## Running the Application

### Start the Central Server (Port 3000)

```bash
python servers/server.py
```

The central server handles:
- Ride matching
- Driver assignments
- Queue management
- Database operations

### Start Driver Applications

Open separate terminal windows for each driver:

```bash
# Driver 1 (port 3001)
python drivers/driver1.py

# Driver 2 (port 3002) - after creating driver2.py with port=3002
# python drivers/driver2.py

# And so on for other drivers...
```

### Start User Applications

Open separate terminal windows for each user:

```bash
# User 1 (port 3006)
python user/user1.py

# User 2 (port 3007) - after creating user2.py with port=3007
# python user/user2.py

# And so on for other users...
```

## Access the Application

Open your browser and navigate to:

- **User 1**: http://localhost:3006
- **Driver 1**: http://localhost:3001
- **Central Server**: http://localhost:3000

## Testing the Application

1. **Request a Ride**:
   - Open a user page (e.g., http://localhost:3006)
   - Fill in pickup location, drop-off location, and contact number
   - Click "Book Now"

2. **Accept a Ride**:
   - Open a driver page (e.g., http://localhost:3001)
   - Wait for ride requests to appear
   - Click "Accept Ride" to accept a user's ride request

3. **Observe the Flow**:
   - User will see driver details and ETA
   - Driver status updates in real-time
   - OTP is generated and shown to the user
   - Ride status changes: pending → accepted → reached → completed

4. **Test Queue System**:
   - Request multiple rides when all drivers are busy
   - Rides will be queued
   - When a driver completes a ride, they'll be auto-assigned to the next queued ride

## Database Schema

### Users Table
- `id`: Primary key
- `user_id`: Unique identifier (u1, u2, etc.)
- `name`: User name

### Drivers Table
- `id`: Primary key
- `driver_id`: Unique identifier (d1, d2, etc.)
- `name`: Driver name
- `available`: Boolean availability status
- `assigned_user_id`: Currently assigned user

### Rides Table
- `id`: Primary key
- `user_id`: User who requested the ride
- `driver_id`: Assigned driver
- `status`: pending, accepted, reached, completed
- `source`: Pickup location
- `destination`: Drop-off location
- `source_lat/lng`: Pickup coordinates
- `dest_lat/lng`: Destination coordinates
- `contact_no`: User's contact number
- `otp`: One-time password for verification
- `created_at`: Timestamp

## DB_CONFIG Details

The database configuration is managed through the `.env` file and loaded in `db_utils.py`:

```python
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'dbname': os.getenv('DB_NAME', 'amazon_rides'),
    'user': os.getenv('DB_USER', 'amazon_user'),
    'password': os.getenv('DB_PASSWORD', 'Shanu@123'),
    'port': int(os.getenv('DB_PORT', '5432'))
}
```

This configuration ensures:
- Secure credential management
- Easy environment switching
- Default fallback values

## Troubleshooting

### Database Connection Issues

If you get connection errors:

```bash
# Check PostgreSQL is running
brew services list  # macOS
sudo systemctl status postgresql  # Linux

# Verify database exists
psql -U amazon_user -d amazon_rides -h localhost

# If password authentication fails, edit pg_hba.conf
# Change 'peer' to 'md5' for local connections
```

### Port Already in Use

If a port is already in use:

```bash
# Find the process using the port
lsof -i :3000  # Replace with your port number

# Kill the process
kill -9 <PID>
```

### Module Not Found Errors

Make sure all dependencies are installed:

```bash
pip install --upgrade -r requirements.txt
```

## Project Structure

```
amazonrides1/
├── .env                    # Environment variables
├── db_utils.py            # Database utility functions
├── schema.sql             # Database schema
├── requirements.txt       # Python dependencies
├── servers/
│   └── server.py         # Central server (port 3000)
├── drivers/
│   ├── driver1.py        # Driver 1 app (port 3001)
│   └── public/
│       └── index.html    # Driver UI
└── user/
    ├── user1.py          # User 1 app (port 3006)
    └── public/
        └── index.html    # User UI
```

## Creating Additional Users/Drivers

To create additional user or driver instances:

1. **For Users**: Copy `user/user1.py` to `user/user2.py`
   - Change `user_id = 'u2'`
   - Change `port = 3007`

2. **For Drivers**: Copy `drivers/driver1.py` to `drivers/driver2.py`
   - Change `driver_id = 'd2'`
   - Change `port = 3002`

## License

This project is for educational purposes.
