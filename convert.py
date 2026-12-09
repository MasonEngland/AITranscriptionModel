import os
import subprocess
from concurrent.futures import ThreadPoolExecutor


def is_musescore(fname: str) -> bool:
    return fname.endswith(".mscz")


def run(job):
    return subprocess.run(job, capture_output=True, text=True, check=True)


dir = os.getcwd()
files = os.listdir(dir + "/data")
muse_files = filter(is_musescore, files)

jobs = []
for file in muse_files:
    jobs.append(["python3", "process_score.py", file])


with ThreadPoolExecutor() as tpe:
    results = list(tpe.map(run, jobs))
    print(results)
