import socket
import pyaudio

# ===== CONFIG =====
UDP_IP = "192.168.1.100"  # CHANGE this → receiver's IP address
UDP_PORT = 5005
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

# ===== SETUP AUDIO INPUT =====
audio = pyaudio.PyAudio()
stream = audio.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)

# ===== SETUP UDP SOCKET =====
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print(f"📤 Sending microphone audio to {UDP_IP}:{UDP_PORT}")
print("Press CTRL + C to stop.\n")

try:
    while True:
        data = stream.read(CHUNK)
        sock.sendto(data, (UDP_IP, UDP_PORT))
except KeyboardInterrupt:
    print("\nStopped by user.")

# ===== CLEANUP =====
stream.stop_stream()
stream.close()
audio.terminate()
sock.close()

print("Sender closed.")
# repo hosted at Github