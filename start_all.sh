#!/bin/bash

echo "==================================="
echo "Amazon Rides - Setup & Start Script"
echo "==================================="
echo ""

# Function to check if PostgreSQL is running
check_postgres() {
    if ! pg_isready -q; then
        echo "❌ PostgreSQL is not running!"
        echo "Please start PostgreSQL and run this script again."
        exit 1
    fi
    echo "✅ PostgreSQL is running"
}

# Function to setup database
setup_database() {
    echo ""
    echo "Setting up database..."
    
    # Check if database exists
    if psql -U postgres -lqt | cut -d \| -f 1 | grep -qw amazon_rides; then
        echo "✅ Database 'amazon_rides' exists"
    else
        echo "Creating database..."
        psql -U postgres -c "CREATE DATABASE amazon_rides;"
        psql -U postgres -c "CREATE USER amazon_user WITH PASSWORD 'Shanu@123';"
        psql -U postgres -c "GRANT ALL PRIVILEGES ON DATABASE amazon_rides TO amazon_user;"
    fi
    
    # Run setup SQL
    echo "Running database setup..."
    psql -U postgres -d amazon_rides -f db_setup.sql
    psql -U postgres -d amazon_rides -c "GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO amazon_user;"
    psql -U postgres -d amazon_rides -c "GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO amazon_user;"
    
    echo "✅ Database setup complete"
}

# Function to install dependencies
install_deps() {
    echo ""
    echo "Installing Python dependencies..."
    pip install -q -r requirements.txt
    echo "✅ Dependencies installed"
}

# Main script
echo "Step 1: Checking PostgreSQL..."
check_postgres

echo ""
read -p "Do you want to setup/reset the database? (y/n): " setup_db
if [ "$setup_db" = "y" ]; then
    setup_database
fi

echo ""
read -p "Do you want to install/update Python dependencies? (y/n): " install
if [ "$install" = "y" ]; then
    install_deps
fi

echo ""
echo "==================================="
echo "Starting Amazon Rides Application"
echo "==================================="
echo ""
echo "Starting servers in background..."
echo ""

# Start central server
echo "🚀 Starting Central Server (port 3000)..."
python servers/server.py > logs/server.log 2>&1 &
echo "   PID: $!"
sleep 2

# Start drivers
echo ""
echo "🚗 Starting Drivers..."
for i in {1..5}; do
    port=$((3000 + i))
    echo "   Driver $i (port $port)..."
    python drivers/driver$i.py > logs/driver$i.log 2>&1 &
    sleep 0.5
done

# Start users
echo ""
echo "👥 Starting Users..."
for i in {1..10}; do
    port=$((3005 + i))
    echo "   User $i (port $port)..."
    python user/user$i.py > logs/user$i.log 2>&1 &
    sleep 0.5
done

echo ""
echo "==================================="
echo "✅ All servers started!"
echo "==================================="
echo ""
echo "Access the application:"
echo ""
echo "Drivers:"
echo "  - Driver 1: http://localhost:3001"
echo "  - Driver 2: http://localhost:3002"
echo "  - Driver 3: http://localhost:3003"
echo "  - Driver 4: http://localhost:3004"
echo "  - Driver 5: http://localhost:3005"
echo ""
echo "Users:"
echo "  - User 1: http://localhost:3006"
echo "  - User 2: http://localhost:3007"
echo "  - User 3: http://localhost:3008"
echo "  - User 4: http://localhost:3009"
echo "  - User 5: http://localhost:3010"
echo "  - User 6: http://localhost:3011"
echo "  - User 7: http://localhost:3012"
echo "  - User 8: http://localhost:3013"
echo "  - User 9: http://localhost:3014"
echo "  - User 10: http://localhost:3015"
echo ""
echo "Logs are available in the logs/ directory"
echo ""
echo "To stop all servers, run: ./stop.sh"
echo "==================================="
