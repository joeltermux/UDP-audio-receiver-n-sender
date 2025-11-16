import socket
import pyaudio

# ===== CONFIG =====
UDP_IP = "0.0.0.0"            # Listen on all interfaces
UDP_PORT = 5005               # Must match sender
CHUNK = 1024                  # Receiving packet size
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

# ===== SETUP AUDIO =====
audio = pyaudio.PyAudio()
stream = audio.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    output=True)

# ===== SETUP UDP SOCKET =====
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

print(f"🎧 Listening for UDP audio on port {UDP_PORT} ...")

try:
    while True:
        data, addr = sock.recvfrom(CHUNK)
        stream.write(data)
except KeyboardInterrupt:
    print("\nStopped by user.")

# ===== CLEANUP =====
stream.stop_stream()
stream.close()
audio.terminate()
sock.close()

print("Receiver closed.")
# repo hosted at Github