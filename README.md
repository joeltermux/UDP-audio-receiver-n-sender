# 🎧 UDP Live Audio Streamer (Python)

A simple and fast real-time audio streaming system using **UDP sockets** and **PyAudio**. Works on Windows, Linux, Mac, and even Android (via Termux).

---

## 🚀 Features

* Real-time microphone → network streaming
* Very low latency (0.1–0.3s)
* Easy sender/receiver setup
* Works on WiFi / LAN / Hotspot
* Cross-platform

---

## 📂 Project Files

| File          | Description                                      |
| ------------- | ------------------------------------------------ |
| `sender.py`   | Captures microphone audio and streams it via UDP |
| `receiver.py` | Receives UDP audio and plays it in real time     |
| `README.md`   | Documentation                                    |

---

## 🛠 Requirements

Install dependencies:

```bash
pip install pyaudio
```

If PyAudio fails on Windows, install using:

```bash
pip install pipwin
pipwin install pyaudio
```

---

## 🎤 How to Use the Sender

Edit the IP address of the receiver in `sender.py`:

```python
UDP_IP = "RECEIVER_IP_HERE"
```

Then run:

```bash
python sender.py
```

This will start streaming microphone audio to the receiver.

---

## 🎧 How to Use the Receiver

Run:

```bash
python receiver.py
```

You should see:

```
Listening for UDP audio on port 5005 ...
```

---

## 📡 Network Notes

* Both devices must be on the **same network** (WiFi / Hotspot / LAN).
* Find your receiver’s IP:

  * Windows: `ipconfig`
  * Linux/Mac: `ifconfig` or `ip addr`

---

## ⚙️ Customisation

You can modify in both scripts:

* `RATE` (audio quality)
* `CHANNELS`
* `UDP_PORT`
* `CHUNK` (latency)

---

## 🎉 Future Improvements

* Waveform visualization
* GUI version (Tkinter / PyQt)
* Auto reconnect
* Noise suppression
* Android app version

---

Made with ❤️ using Python By DRJR.
