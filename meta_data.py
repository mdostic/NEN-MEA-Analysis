import h5py
import numpy as np
import os


def create_mea_data(filename, name, stream = 'Stream_0'):

    os.makedirs(name, exist_ok=True)
    with h5py.File('C:\\Users\\20md9\\Desktop\Code\\Tashifa-MEA Data\\Tashifa-MEA Data\Multiwell\\20241113_Neurons_001_mwd.h5', 'r') as f:

        analog_stream = f['Data']['Recording_0']['AnalogStream'][stream]['ChannelData']
        print(analog_stream.shape)
        # for start in range(0, dset.shape[1], chunk_size):
        #     stop = start + chunk_size
        #     chunk = dset[:, start:stop]

def get_metadata(group):
    return group.attrs.items()

def print_metadata(group):
    # ACESSSES METADATA
    for key, val in group.attrs.items():
        if isinstance(val, bytes):
            val = val.decode()  # decode byte strings to normal text
        print(f"{key}: {val}")
    


    # Access a specific dataset
    # data = f['/path/to/dataset'][:]

# LOADS AND SAVES DATA
# with h5py.File('C:\\Users\\20md9\\Desktop\Code\\Tashifa-MEA Data\\Tashifa-MEA Data\Multiwell\\20241113_Neurons_001_mwd.h5', 'r') as f:
#     analog_stream = f['Data']['Recording_0']['AnalogStream']['Stream_0']['ChannelData'][:]
#     np.save('neuronsMWD.npy', analog_stream)

with h5py.File('C:\\Users\\20md9\\Desktop\Code\\Tashifa-MEA Data\\Tashifa-MEA Data\Multiwell\\20241113_Neurons_001_mwd.h5', 'r') as f:
    obj = f['Data']['Recording_0']['AnalogStream']['Stream_0']['InfoChannel']
    print_metadata(obj)
    for i in range(36):
        print(obj[i])
    # print_metadata(f['Data']['Recording_0'])

# sampling_rate = 20000
# interval = 1 / sampling_rate
# data = np.load("neuronsMWD.npy")

# print(data[1][2])
