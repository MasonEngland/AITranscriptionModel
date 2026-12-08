import librosa
import numpy as np


time_series, sr = librosa.load("./blues packet lick 1.mp3", sr=22050)

cqt = np.abs(librosa.cqt(y=time_series, sr=sr))

log_scaled = librosa.amplitude_to_db(cqt, ref=np.max)

np.save("./test_out.npy", log_scaled)





print(log_scaled)