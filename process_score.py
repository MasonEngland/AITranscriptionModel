import subprocess
import sys
import os
from abc_xml_converter import convert_xml2abc
from music21 import converter
from random import randint

if (len(sys.argv) < 1):
    print("At least 1 argument is required. Usage: 'process_score.py <file_name>'")
    sys.exit(1)

if os.name == "Darwin":
    executable = "/Applications/MuseScore 4.app/Contents/MacOS/mscore"
elif os.name == 'posix':
    executable  = "musescore"
else:
    print("You need to run on MacOS or linux")
    sys.exit(1)

raw_name = sys.argv[1]
subprocess.run([executable, "-o", "temp.musicxml", raw_name])
file_name = raw_name.split(".")[0]
score = converter.parse("temp.musicxml")

total_measures = len(score.parts[0].getElementsByClass("Measure"))
print(total_measures)


for part in score.parts:
    start = 0
    counted_measures = 0
    while (counted_measures < total_measures):
        part_name = part.partName
        chunk_size = randint(4, 16)
        measure_end = min(start + chunk_size, total_measures)
        chunk = part.measures(start, measure_end)

        chunk.write("musicxml", fp="temp.musicxml")
        abc_string = convert_xml2abc(file_to_convert="temp.musicxml")
        with open(f"ScoreAbc/{file_name}-{part_name}(m{start}-{measure_end})-abc.txt", "w", encoding="utf-8") as file:
            file.write(abc_string)
        subprocess.run([executable, "-o", f"ScoreWav/{file_name}-{part_name}(m{start}-{measure_end}).wav", "temp.musicxml"], check=True)
        counted_measures += len(chunk.getElementsByClass("Measure"))
        start += len(chunk.getElementsByClass("Measure"))







