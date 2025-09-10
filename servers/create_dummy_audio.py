import numpy as np
import soundfile as sf

# Sample rate
sr = 22050  # standard audio rate
# Duration: 1 second
t = np.linspace(0, 1, sr, False)
# 440 Hz sine wave (A4 note)
tone = 0.5 * np.sin(2 * np.pi * 440 * t)

# Save to 'create_dummy_audio.wav'
sf.write('create_dummy_audio.wav', tone, sr)
print("Dummy audio file 'create_dummy_audio.wav' created!")
