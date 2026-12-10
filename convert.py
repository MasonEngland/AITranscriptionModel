import sys
import os
import subprocess
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor


USAGE_MSG = "Usage: python convert.py [musicxml | abc | wav | spectrogram]"


def is_musescore(fname: str) -> bool:
    return fname.endswith(".mscz")

def is_txt(fname):
    return fname.endswith(".txt")

def is_audio(fname):
    return fname.endswith(".wav") or fname.endswith(".mp3")

def is_spec(fname):
    return fname.endswith(".npy")

def is_spec(fname):
    return fname.endswith(".npy")

def run(job):
    return subprocess.run(job, capture_output=True, text=True, check=True)


def filter_data(path: str, my_filter: Callable):
    dir = os.getcwd()
    files = os.listdir(dir + "/" + path)
    return filter(my_filter, files)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(USAGE_MSG)
        sys.exit(1)

    match sys.argv[1]:
        case "musicxml":
            files = filter_data("scores/", is_musescore)
            program = "process_score.py"
        case "spectrogram":
            audio_files = filter_data("spectrograms/", is_audio)
            program = "spectrogram.py"
        case _:
            print(USAGE_MSG)
            sys.exit(1)

    jobs = []
    for file in files:
        jobs.append(["python3", program, file])

    with ThreadPoolExecutor() as tpe:
        results = list(tpe.map(run, jobs))
        print(results)
