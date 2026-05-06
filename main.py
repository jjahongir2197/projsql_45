from flask import Flask, request

app = Flask(__name__)

processed_requests = set()

@app.route('/payment', methods=['POST'])
def payment():
    request_id = request.headers.get('X-Request-ID')

    if request_id in processed_requests:
        return "Already processed"

    processed_requests.add(request_id)

    return "Payment success"
