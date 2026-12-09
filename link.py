from convert import filter_data, is_txt, is_spec

abc_list = filter_data("SpecAbc/", is_txt)
abc_list.sort()

spectrogram_list = filter_data("spectrograms/", is_spec)
spectrogram_list.sort()

output = "abc, npy"
with open("data/training-data.csv", "w") as f:
    for i in range(len(abc_list)):
        output += "\n" + abc_list[i] + ", " + spectrogram_list[i]
    f.write(output)

