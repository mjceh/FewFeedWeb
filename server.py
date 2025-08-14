from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='.')
CORS(app)

VALID_CODES = ["12345"]

@app.route('/verify_code', methods=['POST'])
def verify_code():
    data = request.get_json()
    code = data.get('code')
    if code in VALID_CODES:
        return jsonify({"status":"ok","token":"VALID_TOKEN_EXAMPLE"})
    else:
        return jsonify({"status":"fail"})

@app.route('/<path:filename>')
def serve_file(filename):
    response = send_from_directory(os.getcwd(), filename)
    response.headers['Content-Security-Policy'] = "default-src 'self' https://v2.fewfeed.com/; script-src 'self'; object-src 'none'; frame-ancestors 'none';"
    return response

@app.route('/')
def index():
    response = send_from_directory(os.getcwd(), 'subscription.html')
    response.headers['Content-Security-Policy'] = "default-src 'self' https://v2.fewfeed.com/; script-src 'self'; object-src 'none'; frame-ancestors 'none';"
    return response

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
