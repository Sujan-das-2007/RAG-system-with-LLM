# converts videos to mp3

# import sys
# sys.path.append("C:/Users/dsuja/AppData/Local/Programs/Python/Python313/Lib/")

import os
import subprocess


files = os.listdir("videos")
print(files)

i=0
for file in files:
    # tutorial_number = file.split(" [")[0].split(" #")[1]
    # print(tutorial_number)
    print(file)
    subprocess.run(["ffmpeg"," -i ",f"videos/{file}",f"audios/{i}.mp3"])
    i=i+1


