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
a=play_sound.Son()
b=open_img.Image()
c=Maitre.Maitre()
d=Reader.Reader()

temps_diff=time.time()-temps
temps_a_attendre = 600
# temps_a_attendre = 5
temps_qui_faut_attendre=temps_a_attendre-temps_diff
if not temps_qui_faut_attendre<0:
    time.sleep(temps_qui_faut_attendre)
a.dontchangevolume_set()
# 
c.closer_activate()
# 
a.play("cuisine")
time.sleep(120)
# time.sleep(10)
c.open_url("https://cornhub.website")
time.sleep(120)
# time.sleep(10)
b.affiche("woman",secondes=20)
# b.affiche("woman",secondes=2)
time.sleep(120)
# time.sleep(10)

os.system("start notepad")
time.sleep(1)
c.write_keyboard("J'aime pas les noix et les arbres")



time.sleep(120)
# time.sleep(10)
a.play("zombie")
time.sleep(120)
# time.sleep(10)
os.system("start notepad")
time.sleep(1)
c.write_keyboard("Nate Higgers.")

time.sleep(600)
# time.sleep(10)
a.dontchangevolume_stop()
# 
time.sleep(1)
# 
a.turn_up()
# 
time.sleep(1)
# 
a.dontchangevolume_set()
# 
a.play("pique-nique")
time.sleep(600)