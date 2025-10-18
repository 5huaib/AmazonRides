from flask import Flask, render_template_string
import os

app = Flask(__name__)

user_id = 'u10'
port = 3015

HTML_TEMPLATE = open('user/public/index.html', 'r').read()

@app.route('/')
def index():
    # Replace the userId in the HTML
    html = HTML_TEMPLATE.replace("const userId = 'u1'", f"const userId = '{user_id}'")
    # Replace the visible user text
    html = html.replace("User u1 - Premium", f"User {user_id} - Premium")
    # Replace the title
    html = html.replace("<title>Amazon Rides - User u1</title>", f"<title>Amazon Rides - User {user_id}</title>")
    return render_template_string(html)

if __name__ == '__main__':
    print(f"Starting User {user_id} server on port {port}...")
    print(f"Access at: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)
