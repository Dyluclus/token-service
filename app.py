from flask import Flask, request, jsonify
import requests
import hashlib
import time
import random

app = Flask(__name__)

# 你的融云配置 - 一定记得改成你自己的！
APP_KEY = "sfci50a7sdm8i"
APP_SECRET = "YbwZAtbY1LhpZ"
API_URL = "https://api.rong-api.com/user/getToken.json"

def get_signature(nonce, timestamp):
    """生成融云API签名"""
    sha1 = hashlib.sha1()
    sha1.update(f"{APP_SECRET}{nonce}{timestamp}".encode('utf-8'))
    return sha1.hexdigest()

@app.route('/get_token', methods=['GET'])
def get_token():
    user_id = request.args.get('user_id', f"user_{random.randint(1000, 9999)}")
    name = request.args.get('name', f"被试{user_id}")
    
    nonce = str(random.randint(1000, 9999))
    timestamp = str(int(time.time() * 1000))
    
    headers = {
        "App-Key": APP_KEY,
        "Nonce": nonce,
        "Timestamp": timestamp,
        "Signature": get_signature(nonce, timestamp)
    }
    
    data = {
        "userId": user_id,
        "name": name
    }
    
    response = requests.post(API_URL, headers=headers, data=data)
    return jsonify(response.json())

@app.route('/')
def index():
    return "Token服务已启动，使用 /get_token 获取Token"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)