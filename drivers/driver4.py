from flask import Flask, render_template_string
import os

app = Flask(__name__)

driver_id = 'd4'
port = 3004

HTML_TEMPLATE = open('drivers/public/index.html', 'r').read()

@app.route('/')
def index():
    # Replace the driverId in the HTML using f-string
    html = HTML_TEMPLATE.replace("const driverId = 'd1'", f"const driverId = '{driver_id}'")
    html = html.replace('id="driverIdDisplay" class="p-2 border rounded-md font-mono bg-gray-100">d1<', f'id="driverIdDisplay" class="p-2 border rounded-md font-mono bg-gray-100">{driver_id}<')
    return render_template_string(html)

if __name__ == '__main__':
    print(f"Starting Driver {driver_id} server on port {port}...")
    print(f"Access at: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)
