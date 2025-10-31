# 🌐 Edge Computing IoT Dashboard

A real-time IoT edge dashboard built using **Flask**, **Flask-MQTT**, and **Flask-SocketIO**.  
This project connects a **web interface** to an **MQTT broker** and allows users to **publish** and **subscribe** to IoT data streams live, all from their browser.

---

## 🚀 Features

✅ Real-time data streaming using **Socket.IO**  
✅ MQTT-based edge data communication (**publish/subscribe**)  
✅ Web dashboard built with **Bootstrap 5**  
✅ No external HTML files — single Python file app  
✅ Visual message feed with **live updates**  
✅ JSON-based message publishing interface  
✅ Auto-subscription to topics on startup  

---

## 🧠 System Architecture

### Core Idea:
This app acts as a **bridge between MQTT and WebSocket** — it listens to MQTT messages and broadcasts them live to all connected browser clients.


### Step-by-step Mechanism:

1. **IoT Devices** (or any MQTT clients) publish data to a topic, e.g., `edge/sensor/temperature`.
2. **Flask-MQTT** connects to the MQTT broker (default: `broker.emqx.io:1883`) and subscribes to topics.
3. When a message arrives, Flask-MQTT triggers `handle_mqtt_message()` which:
   - Decodes the message payload.
   - Emits the message to connected browsers via **SocketIO** (`mqtt_message` event).
4. **Browser clients** receive messages instantly (real-time update, no refresh needed).
5. The dashboard displays messages in a **formatted live feed**.
6. From the web UI, users can:
   - Publish data to any MQTT topic.
   - Subscribe dynamically to any topic (supports wildcards like `edge/#`).

---

## 🧩 Tech Stack

| Component | Technology | Role |
|------------|-------------|------|
| Backend | Flask + Flask-MQTT + Flask-SocketIO | Handles MQTT & WebSocket communication |
| Frontend | HTML + Bootstrap 5 + Vanilla JS | Live dashboard UI |
| Messaging | MQTT (broker.emqx.io) | Real-time IoT data transport |
| WebSocket Layer | Socket.IO | Bi-directional updates between server and client |

---

## ⚙️ Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/edge-iot-dashboard.git
cd edge-iot-dashboard
```
### 2. Create a Python virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # for Linux/macOS
venv\Scripts\activate         # for Windows
```
### 3. Install dependencies
```bash
pip install flask flask-mqtt flask-socketio
```
### 4. Run the app
```bash
app.py
```
### You should see:
```bash
🚀 Starting Edge Computing IoT Dashboard
📡 MQTT Broker: broker.emqx.io
🌐 Web Interface: http://localhost:5000
```
### 5. Open the dashboard
Visit → http://localhost:5000
---

## 🖥️ Usage Guide

### 🟢 Publishing Messages

1. **Enter Topic** (e.g., `edge/sensor/temperature`)
2. **Enter JSON Payload:*
3. Click **"Publish to Edge Network"**
4. Message will be sent to MQTT broker and appear live in the dashboard

### 📡 Subscribing to Topics

1. **Enter Topic Pattern:**
   - `edge/#` → All topics starting with `edge/`
   - `sensor/+/temperature` → Temperature from any sensor
   - `factory/machine1/#` → All data from machine1

2. Click **"Subscribe to Topic"**
3. Incoming MQTT messages will appear in the **Live Edge Data Stream** section

### 🧪 Testing with Multiple Clients

Open **2 browser tabs** at `http://localhost:5000`:

- **Tab 1:** Publish a message
- **Tab 2:** Instantly receives the message

This demonstrates **real-time distributed communication**.

---

## 🧰 Project Structure
edge_iot_dashboard/
│
├── app.py # Main Flask application (single file)
├── README.md # This documentation
├── requirements.txt # Python dependencies
└── LICENSE # MIT License

---

**No `templates/` or `static/` folders required!**  
HTML is embedded directly in Python using `render_template_string`.

---

## 🔍 Key Code Sections Explained

### 1. MQTT Configuration

app.config['MQTT_BROKER_URL'] = 'broker.emqx.io'
app.config['MQTT_BROKER_PORT'] = 1883
app.config['MQTT_KEEPALIVE'] = 60
mqtt = Mqtt(app)


Connects to the EMQX public broker. Replace with your broker for production.

### 2. SocketIO Setup
socketio = SocketIO(app, cors_allowed_origins="*")


Enables real-time communication between Flask and web clients.

### 3. MQTT → Web Bridge

@mqtt.on_message()
def handle_mqtt_message(client, userdata, message):
data = {"topic": message.topic, "payload": message.payload.decode()}
socketio.emit('mqtt_message', data=data)


When MQTT receives a message, it pushes to all browsers instantly.

### 4. Web → MQTT Bridge

@socketio.on('publish')
def handle_publish(json_str):
data = json.loads(json_str)
mqtt.publish(data['topic'], data['message'])


Browser sends publish request → Flask receives → Publishes to MQTT broker.

---

## 🧪 Testing with External Tools

### Using Mosquitto CLI

**Publish:**


### Using MQTT Explorer

1. Download [MQTT Explorer](http://mqtt-explorer.com/)
2. Connect to `broker.emqx.io:1883`
3. Subscribe to `edge/#`
4. Publish messages and watch them appear in your dashboard

---

## ⚠️ Important Notes

- **Public Broker:** Uses `broker.emqx.io` (free, public). **Not secure for production.**  
  Replace with private broker (e.g., Mosquitto on localhost).

- **Development Server:** Flask's Werkzeug is not production-ready.  
  Use **Gunicorn** or **Eventlet** for deployment.

- **JSON Validation:** No input validation. Malformed JSON may break rendering.

- **Firewall:** Ensure ports **1883** (MQTT) and **5000** (HTTP) are open.

---

## 🚧 Future Enhancements

- [ ] Add **Chart.js** for sensor trend visualization
- [ ] Implement **authentication** for secure pub/sub
- [ ] **Edge analytics** (threshold alerts, anomaly detection)
- [ ] **Docker containerization** for easy deployment
- [ ] **InfluxDB/SQLite** for message logging
- [ ] **SSL/TLS** for secure MQTT connection
- [ ] **Mobile app** integration (React Native/Flutter)

---

## 👨‍💻 Author

**Arihant Jain**  
Engineering Student | Edge Computing & IoT Enthusiast

🔗 [GitHub](https://github.com/Arihant0008) | 📧 [Email](mailto:jain.arihant0008@gamil.com)

---

## 🧩 License

MIT License – Free to use, modify, and distribute.

See [LICENSE](LICENSE) for details.

---

## 📚 References & Resources

- [Flask-MQTT Documentation](https://flask-mqtt.readthedocs.io/)
- [Flask-SocketIO Documentation](https://flask-socketio.readthedocs.io/)
- [MQTT Protocol Overview](https://mqtt.org/)
- [EMQX Public Broker](https://www.emqx.com/en/mqtt/public-mqtt5-broker)

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## ⭐ Show Your Support

If you found this project helpful, give it a ⭐ on GitHub!

---

**Built with ❤️ for the IoT and Edge Computing community**


