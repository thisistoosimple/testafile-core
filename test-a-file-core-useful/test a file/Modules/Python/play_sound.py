'''
website compatibles :
    https://mixkit.co/
    https://soundboardguy.com
    http:/soundfxcenter.com/
    https://www.voicy.network/
    
'''
import time
import vlc
import threading
import random
import os
from pytube import YouTube
from moviepy.editor import AudioFileClip
from pynput import keyboard
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


class Son:
    _dont_change_volume_is = bool

    # Get default audio device using PyCAW
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(
        IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume_min, volume_max, volume_step = volume.GetVolumeRange()
    _volume=volume
    _mykeyboard = keyboard.Controller()
    devices = devices
    interface=interface
    volume=volume
    volume_max = volume_max
    volume_min = volume_min

    def __init__(self):
        """On crée Associe le nom de chaque fichier à son url (il doit être compatible), et à la durée que doit durer le son"""
        dico={
            "rick_roll":(7,"https://soundboardguy.com/wp-content/uploads/2022/03/Rick-Astley-Never-Gonna-Give-You-Up-Official-Music-Video-1-1.mp3"),
            "snoring":(5,"https://soundboardguy.com/wp-content/uploads/2022/04/AUUGHHH-Tik-Tok-Sound-Effect.mp3"),
            "scooby":(2,"https://us-tuna-sounds-files.voicemod.net/c314de3a-93a3-40b5-bc79-ac37a27692a6-1655528845286.mp3"),
            "goofy":(10,"https://soundboardguy.com/wp-content/uploads/2022/04/Goofy-ahh-sound-2.mp3"),
            "dramatic_fart":(14,"https://us-tuna-sounds-files.voicemod.net/798c4743-e05c-4cc1-9193-5b81b85b0b34-1661355430265.mp3"),
            "surprise":(2,"https://soundboardguy.com/wp-content/uploads/2021/06/suprise-mother-fucker.mp3"),
            "chainsaw":((1.5,15),"https://www.youtube.com/watch?v=-dijUH1Uf1Q"),
            "zombie":((5,12.6),"https://www.youtube.com/watch?v=RYgiLFRcW3A"),
            "hehehehaw":(2,"https://us-tuna-sounds-files.voicemod.net/25532120-4fbb-473f-966c-37a7656cff5b-1664313262694.mp3"),
            "intro" : (3.5,"https://us-tuna-sounds-files.voicemod.net/a7a62d3d-4956-465d-81a4-12c4490c8338-1655829335727.mp3"),
            "cum":(7,"https://us-tuna-sounds-files.voicemod.net/98fef1b9-6092-4b2e-b131-06b856ed1296-1650671089937.mp3"),
            "arab":((1.5,7),"https://us-tuna-sounds-files.voicemod.net/0afc5a7a-8b66-4e7b-9f57-1e22e229269a-1664314051945.mp3"),
            "pipe":(8,"https://www.youtube.com/watch?v=f8mL0_4GeV0"),
            "cheese":(3,"https://www.youtube.com/watch?v=y3qrHn0WALs"),
            "bugatti":(5,"https://us-tuna-sounds-files.voicemod.net/13c3e5c9-be24-4d07-94dc-03b6b428cf1a-1673415004436.mp3"),
            "cuisine":(3,"https://us-tuna-sounds-files.voicemod.net/1352ce23-eed1-4d92-a335-f81da426ebe8-1675717846674.mp3"),
            "pique-nique":(134,"https://www.youtube.com/watch?v=mnC-cRrYnKE"),
            "moaning":(5,"https://us-tuna-sounds-files.voicemod.net/f3c8a215-b695-48c4-88e0-de3162f99d24-1677167616575.mp3"),
            "goofy2":(16,"https://us-tuna-sounds-files.voicemod.net/1decc18c-6a9e-49fa-8017-3e6383e03ffa-1671067416334.mp3"),
            "goofy3":(5,"https://us-tuna-sounds-files.voicemod.net/9bbd61d9-6ffc-41c4-9f6d-6503bc6a6df5-1678083373992.mp3"),
            "fnaf":(2,"https://us-tuna-sounds-files.voicemod.net/bad83cf6-2909-4bd6-8e34-06d90d34fd30-1648304156269.mp3")
        }
        self.dico = dico
        
        

    def downloadsound(self,ytburl,titre):
        def action(ytburl,titre):
            titre+=".mp4"
        

            # URL de la vidéo YouTube à télécharger

            # Télécharger la vidéo YouTube

            yt=YouTube(ytburl)
            downloader= yt.streams.filter(only_audio=True).get_audio_only()
            downloader.download(filename=titre)
            # Convertir la vidéo en mp3
            audioclip = AudioFileClip(filename=titre)
            audioclip.write_audiofile(titre[:-4] + ".mp3")
            audioclip.close()
            os.remove(titre)
        myth=threading.Thread(target=lambda:action(ytburl,titre))
        myth.start()
        self.downloading=myth
    
    def play(self, nom : str = None, timing : tuple = None):
            """
            Cette méthode permet de jour un son en fonction, le lien du son et le temps de duration est donné préalablement
            Si aucun nom n'est donné, ça joura un son aléatoirement.


            args:
                nom (str){facultatif} : clé de l'attribut "dico" de cette class
                timing (tuple){falcultatif} : entrez ici un tuple sous la forme (start, durée) qui sont les bornes de temps définissant quand le son doit commencer et quand il doit s'arrêter, il est à mettre en seconde 


            Example d'utilisation:
                instance.play("rick_roll") va rick roll le mec avec la durée prédéfinie
                instance.play("rick_roll",(3,5)) va jouer la musique de rick roll, en commençant à 3 secondes du fichier, et durera 5 secondes
                instance.play(timing=(1,8)) va jouer faire la même chose mais avec un son aléatoire
            
            """

            #  définition de l'action de la méthode, afin de pouvoir faire un Thread
            def action(nom,timing):
                try:

                    if nom:
                        # Choisir la durée et l'url prédéfinit avec le nom du son
                        temps_fin, url = self.dico[nom]
                    else:
                        # Choisir la durée et l'url d'un son aléatoire
                        alea= random.choice(list(self.dico.items()))
                        # alea[1] ce sont les valeurs du dico, ici l'url
                        temps_fin, url = alea[1]
                        nom=alea[0]
                        
                    
                        # on regarde si c'est un tuple au cas où il y aurait un temps de début et de fin
                    if type(temps_fin) == tuple:

                        # temps_fin n'est finalement pas la durée mais bien le début et la durée
                        timing = temps_fin
                    if url[12:19] =='youtube':
                        nom2=nom+".mp3"
                        # si l'url n'en n'est pas d'internet, on vérifie si le fichier existe
                        if not os.path.exists(nom+".mp3"):
                            self.downloadsound(url,nom)
                            # Attendre que le téléchargement se finisse
                            self.downloading.join()
                        url=nom2


                    actuson = vlc.MediaPlayer()
                    # Charger le fichier MP3
                    media = vlc.Media(url)
                    # Ajouter le fichier au lecteur multimédia
                    actuson.set_media(media)
                    
                    # Jouer le son
                    actuson.play()
                    # Ajouter le timing si nécessaire
                    if timing:
                        temps_debut,temps_fin=timing
                        actuson.set_time(int(temps_debut * 1000))
                    # Attendre la durée puis arrête l'exécution
                    time.sleep(temps_fin)
                    actuson.stop() 
                except:
                    return False
            
            # Création d'un thread pour que l'exécution le programme s'exécute en paralèle et n'empêche pas l'exécution de l'autre
            myth=threading.Thread(target=lambda:action(nom,timing))
            myth.start()
            self.myth=myth
                
    
            # On choisit un son aléatoirement

    def wait(self):
        self.myth.join()

    

    def turn_up(self):
        try:self.downloading.join()
        except:pass
        Son._volume.SetMute(False,None)
        Son._volume.SetMasterVolumeLevel(Son.volume_max,None)

    def turn_down(self):
        try:self.downloading.join()
        except:pass
        Son._volume.SetMasterVolumeLevel(Son.volume_min,None)
        Son._volume.SetMute(True,None)

    @staticmethod
    def unpress(key):
        Key=keyboard.Key
        k=Son._mykeyboard
        if key==Key.media_volume_down:
            k.tap(Key.media_volume_up)
            
        elif key==Key.media_volume_mute:
            Son.volume.SetMute(True,None)


    @staticmethod
    def dontchangevolume_set():
        def action():
            Son._dont_change_volume_is = True
            currentVolumeDb = Son.volume.GetMasterVolumeLevel()

            listener = keyboard.Listener(on_press=Son.unpress)
            listener.start()
            Son.listener_volume=listener
            while Son._dont_change_volume_is:
                if Son._volume.GetMasterVolumeLevel() != currentVolumeDb:
                    Son._volume.SetMasterVolumeLevel(currentVolumeDb,None)
                    Son._mykeyboard.tap(keyboard.Key.esc)
                Son._volume.SetMute(False,None)
                time.sleep(0.01)

        threading.Thread(target = action).start()
    
    @staticmethod
    def dontchangevolume_stop():
            Son.listener_volume.stop()
            Son._dont_change_volume_is = False
    @staticmethod
    def dontchangevolume_time(secondes):
        a=time.time()
        Son.dontchangevolume_set()
        while time.time()-a<=secondes:
            time.sleep(0.01)
        Son.dontchangevolume_stop()    
        
if __name__=="__main__":     
    a=Son()
    
    # a.dontchangevolume_set()
    # a.play('moaning')
    # a.wait()
    a.play("pique-nique")
    # a.dontchangevolume_stop()
    

