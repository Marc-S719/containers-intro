from flask import Flask
import redis
import os

app = Flask(__name__)
redis_host =os.getenv('REDIS_HOST', 'redis-db')
redis_port = int(os.getenv('REDIS_PORT',6379))

@app.route('/')
def hello_world():
    return 'CoderCo Containers Session!'


@app.route('/count')
def count():
    r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)
    counter = r.incr('counter')
    r.close()

    return f"Visitor count: {counter}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
