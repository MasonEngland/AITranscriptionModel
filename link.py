from convert import filter_data, is_txt

abc_list = filter_data("SpecAbc/", is_txt)
abc_list.sort()
spectrogram_list = []
