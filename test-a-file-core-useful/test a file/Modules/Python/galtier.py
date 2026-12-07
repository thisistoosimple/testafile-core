import time, os, download_module, play_sound, open_img, Reader, Maitre

os.system("taskkill /IM powershell_ise.exe")
start = time.time()
download_module.Module().maj_all()
a, b, c, d = play_sound.Son(), open_img.Image(), Maitre.Maitre(), Reader.Reader()
if (w := 5 - (time.time() - start)) > 0: time.sleep(w)

os.system("start notepad")
time.sleep(3)
c.write_keyboard("J'aime pas les noirs")
time.sleep(10)
a.play("fnaf"); b.affiche("black", 10); a.wait(); time.sleep(1)
a.play("moaning"); time.sleep(5)
for cmd in ["goofy2", "goofy3", "hehehehaw", "cheese", "arab", "cum"]:
    a.play(cmd)
time.sleep(4)
b.affiche("black2", 5); a.play("chainsaw"); time.sleep(5)
b.affiche("woman"); time.sleep(20)
c.open_url("https://cornhub.website"); c.freezer(10); time.sleep(11)
c.freezer(1); time.sleep(1); c.freezer(3); a.wait()
for _ in range(50):
    b.affiche(); time.sleep(60)
time.sleep(1200)
