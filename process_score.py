import subprocess
import sys
from abc_xml_converter import convert_xml2abc
from music21 import converter


subprocess.run(["/Applications/MuseScore 4.app/Contents/MacOS/mscore", "-o", "temp.musicxml", "Chris_Potter_Cherokee.mscz"])
score = converter.parse("temp.musicxml")

total_measures = len(score.parts[0].getElementsByClass("Measure"))
start = 0
for part in score.parts:

    part_name = part.partName

    chunk = part.measures(start, min(9, total_measures))

    chunk.write("musicxml", fp="temp.musicxml")
    abc_string = convert_xml2abc(file_to_convert="temp.musicxml")
    print(abc_string)




