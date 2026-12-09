import subprocess
import sys
from abc_xml_converter import convert_xml2abc
from music21 import converter

if (len(sys.argv) < 1):
    print("At least 1 argument is required. Usage: 'process_score.py <file_name>'")
    sys.exit(1)

raw_name = sys.argv[0]
subprocess.run(["/Applications/MuseScore 4.app/Contents/MacOS/mscore", "-o", "temp.musicxml", raw_name])
file_name = raw_name.split(".")[0]
score = converter.parse("temp.musicxml")

total_measures = len(score.parts[0].getElementsByClass("Measure"))
start = 0
for part in score.parts:

    part_name = part.partName

    chunk = part.measures(start, min(9, total_measures))

    chunk.write("musicxml", fp="temp.musicxml")
    abc_string = convert_xml2abc(file_to_convert="temp.musicxml")
    with open(f"ScoreAbc/{file_name}-{part_name}-abc.txt", "w", encoding="utf-8") as file:
        file.write(abc_string)

    




