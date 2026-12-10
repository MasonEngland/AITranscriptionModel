from convert import filter_data, is_txt, is_spec

abc_filter = filter_data("ScoreAbc_ConcertC/", is_txt)
abc_list = list(abc_filter)
abc_list.sort()

spectrogram_filter = filter_data("spectrograms/", is_spec)
spectrogram_list = list(spectrogram_filter)
spectrogram_list.sort()

output = "abc, npy"
with open("data/training-data.csv", "w") as f:
    for i in range(len(abc_list)):
        output += "\n" + abc_list[i] + ", " + spectrogram_list[i]
    f.write(output)

