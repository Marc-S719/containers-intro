from flask import Flask
import redis

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'CoderCo Containers Session!'


@app.route('/count')
def count():
    r = redis.Redis(host='redis-db', port=6379, decode_responses=True)
    counter = r.incr('counter')
    r.close()

    return f"Visitor count: {counter}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
