# Source - https://stackoverflow.com/a/62872679
# Posted by Shariful Islam Mubin
# Retrieved 2026-11-12, License - CC BY-SA 4.0
import sys
from pydub import AudioSegment
import math

class SplitWavAudioMubin():
    def __init__(self, folder, filename):
        self.folder = folder
        self.filename = filename
        self.filepath = folder + '/' + filename
        
        self.audio = AudioSegment.from_wav(self.filepath)
    
    def get_duration(self):
        return self.audio.duration_seconds
    
    def single_split(self, from_min, to_min, split_filename):
        t1 = from_min * 1000
        t2 = to_min* 1000
        split_audio = self.audio[t1:t2]
        split_audio.export(self.folder + '/' + split_filename, format="wav")
        
    def multiple_split(self, min_per_split):
        total_secs = math.ceil(self.get_duration())
        for i in range(0, total_secs, min_per_split):
            split_fn = str(i) + '_' + self.filename
            self.single_split(i, i+min_per_split, split_fn)
            print(str(i) + ' Done')
            if i == total_secs - min_per_split:
                print('All splited successfully')


# Source - https://stackoverflow.com/a/62872679
# Posted by Shariful Islam Mubin
# Retrieved 2026-11-12, License - CC BY-SA 4.0


# folder = "/home/tlp/ayala/MAGDAD/deepaudio-x/data/hello"
# file = "world.wav"
# split_wav = SplitWavAudioMubin(folder, file)
# split_wav.multiple_split(2)




print("first arg- folder (class) name, sec arg- file to split name")
print(sys.argv[1])
print(sys.argv[2])

folder_name = sys.argv[1]
file_name = sys.argv[2]

folder = "/home/tlp/ayala/MAGDAD/deepaudio-x/data" + '/' + folder_name
file = sys.argv[2]

print(folder)
print(file)

split_wav = SplitWavAudioMubin(folder, file)
split_wav.multiple_split(2)

