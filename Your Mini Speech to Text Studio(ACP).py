# main.py

import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import matplotlib.pyplot as plt
import numpy as np

# =========================
# RECORD AUDIO
# =========================

seconds = 30
sample_rate = 44100

print("Speak now...")

audio = sd.rec(
    int(seconds * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16"
)

sd.wait()

print("Recording saved.")

# Save audio file
write("voice.wav", sample_rate, audio)

# =========================
# SPEECH RECOGNITION
# =========================

recognizer = sr.Recognizer()

with sr.AudioFile("voice.wav") as source:

    recorded_audio = recognizer.record(source)

    text = recognizer.recognize_google(recorded_audio)

print("\n=== SPEECH TO TEXT ===\n")
print(text)

# =========================
# WAVEFORM VISUALIZATION
# =========================

wave = np.squeeze(audio)

plt.plot(wave)

plt.title("Voice Waveform")
plt.xlabel("Samples")
plt.ylabel("Amplitude")

plt.show()