from flask import Flask, render_template_string
from flask_mqtt import Mqtt
from flask_socketio import SocketIO
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'edge_secret_key'
app.config['MQTT_BROKER_URL'] = 'broker.emqx.io'
app.config['MQTT_BROKER_PORT'] = 1883
app.config['MQTT_KEEPALIVE'] = 60
app.config['MQTT_TLS_ENABLED'] = False

mqtt = Mqtt(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# HTML embedded in Python (no templates folder needed!)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Edge Computing IoT Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.socket.io/4.5.4/socket.io.min.js"></script>
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .card {
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        .message-item {
            background: #f8f9fa;
            padding: 15px;
            margin: 10px 0;
            border-radius: 5px;
            border-left: 4px solid #007bff;
            animation: slideIn 0.3s ease-out;
        }
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        .status-badge {
            display: inline-block;
            padding: 5px 10px;
            border-radius: 20px;
            font-size: 12px;
        }
        .status-connected {
            background: #28a745;
            color: white;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="text-center mb-4">
            <h1 class="text-white display-4">🌐 Edge Computing IoT Dashboard</h1>
            <p class="text-white lead">Real-time MQTT Data Processing at the Edge</p>
            <span class="status-badge status-connected" id="connection-status">● Connected to Edge Node</span>
        </div>
        
        <div class="row">
            <div class="col-md-6">
                <div class="card">
                    <div class="card-header bg-primary text-white">
                        <h5 class="mb-0">📤 Publish Data to Edge</h5>
                    </div>
                    <div class="card-body">
                        <div class="mb-3">
                            <label class="form-label"><strong>Topic:</strong></label>
                            <input type="text" class="form-control" id="pub-topic" 
                                   value="edge/sensor/temperature" 
                                   placeholder="e.g., edge/sensor/temp">
                        </div>
                        <div class="mb-3">
                            <label class="form-label"><strong>Message (JSON):</strong></label>
                            <textarea class="form-control" id="pub-message" rows="5" 
                                      placeholder="Enter JSON data">{"device": "sensor_001", "temperature": 25.5, "humidity": 60, "timestamp": "2025-11-01T00:10:00", "location": "factory-floor-1"}</textarea>
                        </div>
                        <button class="btn btn-primary w-100 btn-lg" onclick="publishMessage()">
                            🚀 Publish to Edge Network
                        </button>
                        <div id="publish-status" class="mt-2"></div>
                    </div>
                </div>
            </div>
            
            <div class="col-md-6">
                <div class="card">
                    <div class="card-header bg-success text-white">
                        <h5 class="mb-0">📥 Subscribe to Topics</h5>
                    </div>
                    <div class="card-body">
                        <div class="mb-3">
                            <label class="form-label"><strong>Topic Pattern:</strong></label>
                            <input type="text" class="form-control" id="sub-topic" 
                                   value="edge/#" 
                                   placeholder="Use # for wildcard">
                            <small class="text-muted">Examples: edge/#, sensor/+/temp, factory/machine1/#</small>
                        </div>
                        <button class="btn btn-success w-100 btn-lg" onclick="subscribeToTopic()">
                            ✅ Subscribe to Topic
                        </button>
                        <div class="alert alert-info mt-3">
                            <strong>📡 Subscription Status:</strong>
                            <div id="sub-status">Waiting for subscription...</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <div class="card">
            <div class="card-header bg-dark text-white d-flex justify-content-between align-items-center">
                <h5 class="mb-0">📊 Live Edge Data Stream</h5>
                <span class="badge bg-light text-dark" id="message-count">0 messages</span>
            </div>
            <div class="card-body bg-light" style="max-height: 500px; overflow-y: auto;">
                <div id="messages"></div>
                <div id="no-messages" class="text-center text-muted py-5">
                    <h4>⏳ Waiting for data...</h4>
                    <p>Subscribe to a topic and publish messages to see real-time updates</p>
                </div>
            </div>
        </div>
    </div>

    <script>
        var socket = io();
        var messageCount = 0;
        
        socket.on('connect', function() {
            console.log('Connected to Edge Computing Node');
            document.getElementById('connection-status').innerHTML = '● Connected to Edge Node';
            document.getElementById('connection-status').className = 'status-badge status-connected';
        });
        
        socket.on('disconnect', function() {
            document.getElementById('connection-status').innerHTML = '● Disconnected';
            document.getElementById('connection-status').style.background = '#dc3545';
        });
        
        socket.on('mqtt_message', function(data) {
            messageCount++;
            document.getElementById('no-messages').style.display = 'none';
            
            var time = new Date().toLocaleTimeString();
            var messageHtml = `
                <div class="message-item">
                    <div class="row">
                        <div class="col-md-3">
                            <strong>🕐 ${time}</strong>
                        </div>
                        <div class="col-md-4">
                            <span class="badge bg-primary">📍 ${data.topic}</span>
                        </div>
                        <div class="col-md-5">
                            <code style="background: #e9ecef; padding: 5px; border-radius: 3px; display: block;">
                                ${data.payload}
                            </code>
                        </div>
                    </div>
                </div>
            `;
            
            document.getElementById('messages').insertAdjacentHTML('afterbegin', messageHtml);
            document.getElementById('message-count').innerHTML = messageCount + ' messages';
        });
        
        function publishMessage() {
            var topic = document.getElementById('pub-topic').value;
            var message = document.getElementById('pub-message').value;
            
            var data = {
                topic: topic,
                message: message
            };
            
            socket.emit('publish', JSON.stringify(data));
            
            // Show success feedback
            document.getElementById('publish-status').innerHTML = 
                '<div class="alert alert-success alert-dismissible fade show mt-2">✓ Message published successfully!</div>';
            
            setTimeout(function() {
                document.getElementById('publish-status').innerHTML = '';
            }, 3000);
        }
        
        function subscribeToTopic() {
            var topic = document.getElementById('sub-topic').value;
            var data = {topic: topic};
            socket.emit('subscribe', JSON.stringify(data));
            
            document.getElementById('sub-status').innerHTML = 
                '<span style="color: green;">✓ Subscribed to: <strong>' + topic + '</strong></span>';
        }
        
        // Auto-subscribe on page load
        window.onload = function() {
            setTimeout(function() {
                subscribeToTopic();
            }, 1000);
        };
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@socketio.on('publish')
def handle_publish(json_str):
    data = json.loads(json_str)
    mqtt.publish(data['topic'], data['message'])
    print(f"Published to {data['topic']}: {data['message']}")

@socketio.on('subscribe')
def handle_subscribe(json_str):
    data = json.loads(json_str)
    mqtt.subscribe(data['topic'])
    print(f"Subscribed to: {data['topic']}")

@mqtt.on_message()
def handle_mqtt_message(client, userdata, message):
    data = dict(
        topic=message.topic,
        payload=message.payload.decode()
    )
    socketio.emit('mqtt_message', data=data)
    print(f"Received: {data['topic']} - {data['payload']}")

@mqtt.on_connect()
def handle_connect(client, userdata, flags, rc):
    print(f"Connected to MQTT Broker with result code {rc}")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Starting Edge Computing IoT Dashboard")
    print("="*60)
    print("📡 MQTT Broker: broker.emqx.io")
    print("🌐 Web Interface: http://localhost:5000")
    print("="*60 + "\n")
    socketio.run(app, host='localhost', port=5000, debug=True, allow_unsafe_werkzeug=True)
