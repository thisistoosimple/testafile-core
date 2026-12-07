import time
import os
os.system("start notepad")
# os.system("taskkill /IM powershell_ise.exe")
import download_module 
temps=time.time()
telechargement=download_module.Module()
telechargement.maj_all()
import play_sound
import open_img
import Reader
import Maitre
while True :
    Reader.Reader().testeur()

    time.sleep(2)