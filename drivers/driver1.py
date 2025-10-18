from flask import Flask, render_template
import os

app = Flask(__name__, template_folder='public')

driver_id = 'd1'
port = 3001

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    print(f"Starting Driver {driver_id} server on port {port}...")
    print(f"Access at: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)