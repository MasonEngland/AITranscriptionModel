import librosa
import numpy as np
import sys


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: you need to have an argument")

    # this can change, but for now its gonna have NO input validation at all
    audio_file = sys.argv[1]
    time_series, sr = librosa.load("./LiveMp3s/" + audio_file, sr=22050)
    fname = audio_file.strip(".wav")

    cqt = np.abs(librosa.cqt(y=time_series, sr=sr))

    log_scaled = librosa.amplitude_to_db(cqt, ref=np.max)

    np.save("./LiveSpecs/" + fname + ".npy", log_scaled)

    print(log_scaled)
