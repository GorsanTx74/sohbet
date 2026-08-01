from flask import Flask, render_template_string
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = 'gizli-anahtar'
socketio = SocketIO(app)

# Tek bir dosya içinde hem sunucu mantığı hem de basit bir web arayüzü tutuyoruz
HTML_PAGE = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Hızlı Mesajlaşma</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f4f9; padding: 20px; }
        #chat { max-width: 500px; margin: auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
        #messages { list-style-type: none; padding: 0; height: 300px; overflow-y: scroll; border: 1px solid #ddd; margin-bottom: 10px; padding: 10px; }
        #messages li { padding: 5px 0; border-bottom: 1px solid #eee; }
        .input-group { display: flex; gap: 10px; }
        input { padding: 10px; font-size: 16px; }
        #messageInput { flex: 1; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; }
    </style>
</head>
<body>
    <div id="chat">
        <h2>Canlı Sohbet</h2>
        <ul id="messages"></ul>
        <div class="input-group">
            <input id="messageInput" type="text" placeholder="Mesajınızı yazın..." autofocus>
            <button onclick="sendMessage()">Gönder</button>
        </div>
    </div>

    <script>
        const socket = io();

        socket.on('message', function(msg) {
            const item = document.createElement('li');
            item.textContent = msg;
            document.getElementById('messages').appendChild(item);
            window.scrollTo(0, document.body.scrollHeight);
        });

        function sendMessage() {
            const input = document.getElementById('messageInput');
            if (input.value) {
                socket.send(input.value);
                input.value = '';
            }
        }

        // Enter tuşuna basınca gönderme
        document.getElementById('messageInput').addEventListener('keypress', function (e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_PAGE)

@socketio.on('message')
def handle_message(msg):
    print(f"Gelen mesaj: {msg}")
    # Gelen mesajı bağlı olan herkese gönder (broadcast)
    send(msg, broadcast=True)

if __name__ == '__main__':
    # 0.0.0.0 ile dış ağlardan gelen bağlantılara da kapıyı açıyoruz
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)