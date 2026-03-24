from moviepy import VideoFileClip

from tkinter.filedialog import *

vid = askopenfilename()
video = VideoFileClip(vid)

aud = video.audio 
aud.write_audiofile("demo.mp3")

print("--END--")







