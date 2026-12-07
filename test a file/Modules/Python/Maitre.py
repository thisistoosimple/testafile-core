import pynput
import threading
import time
import win32gui
from pywinauto import Desktop
import webbrowser
import random
import keyboard as simplekeyboard
'''
urls : https://cornhub.website/
'''
def mkthread(func):
    """
    Ce décorateur permet de faire un thread de la fonction initialement appelée

    returns : 
        thread en cours
    
    """
    def wrapper(*args, **kwargs):
        thread = threading.Thread(target=lambda : func(*args,**kwargs))
        thread.start()
        return thread

    return wrapper

class Maitre:
    _closer_startmenu_is_activate = bool
    _closer_is_activate = bool
    logiciels_bannis =["invite","powershell","gestionnaire","prompt","cmd.exe","rechercher","recherche","démarrer"]
    phrase_ecrire = ["j'ai voté marine","j'aime pas les noirs","je mets le lait avant les céréales"]
    jfgi = ["Comment annoncer à me femme que je suis gay ?","Meilleurs crèmes  pour  agrandir la taille de son sabre laser","https://cornhub.website/"]

    
    def __init__(self):
        self.f_souris = pynput.mouse.Listener(suppress=True)
        self.f_clavier = pynput.keyboard.Listener(suppress=True)
        


    def verification(func):
        def wrapper(self):
            try : 
                func(self)
            except:
                self.__init__()
                func(self)

        return wrapper
    
    @verification
    def demarrer_freeze(self):
        self.f_souris.start()
        self.f_clavier.start()


    def fin_freeze(self):
        self.f_souris.stop()
        self.f_clavier.stop()

    @mkthread
    def freezer(self,secondes):
        self.demarrer_freeze()
        time.sleep(secondes)
        self.fin_freeze()


    
    @staticmethod
    @mkthread
    def closer_startmenu_activate():
        '''activation du détecteur du menu démarrer'''
        Maitre._closer_startmenu_is_activate = True
        while Maitre._closer_startmenu_is_activate:
            desktop = Desktop(backend="uia")
            start_menu = desktop.window(class_name="Windows.UI.Core.CoreWindow")
            if start_menu.exists():
                # le menu démarrer est ouvert
                Maitre.esc()
            else:
                pass
                # Le menu Démarrer est fermé
            time.sleep(0.1)


    @staticmethod
    def closer_startmenu_remove():
        Maitre._closer_startmenu_is_activate = False

    @staticmethod
    def alt_f4():
        '''sert à faire la combinaison de touche alt + f4'''
        c=pynput.keyboard.Controller()
        key = pynput.keyboard.Key
        c.press(key.alt)
        c.press(key.f4)
        c.release(key.alt)
        c.release(key.f4)

    @staticmethod
    def esc():
        '''sert à appuyer sur la touche espace'''
        pynput.keyboard.Controller().tap(pynput.keyboard.Key.esc)

    @staticmethod
    @mkthread
    def closer_activate():
        Maitre._closer_is_activate = True
        while Maitre._closer_is_activate:
            handle = win32gui.GetForegroundWindow()
            titre_fen = win32gui.GetWindowText(handle)
            # pid = win32process.GetWindowThreadProcessId(handle)[-1]
            print(titre_fen)
            for titre in Maitre.logiciels_bannis:
                if titre in titre_fen.lower():
                    # une des fenêtre de la liste est ouverte, alors on la ferme mdr
                    print("je ferme")
                    if not titre =="rechercher" and not titre == "recherche" and not titre =="démarrer":
                        #  Le menu démarrer s'appelle rechercher quand la fenêtre est active
                        Maitre.alt_f4()
                    else :
                        print('nique tes morts')
                        Maitre.esc()
            time.sleep(1)


    
    @staticmethod
    def closer_remove():
        Maitre._closer_is_activate = False
    

    @staticmethod
    @mkthread
    def open_url(lien):
        url = lien
        webbrowser.open_new(url)
        time.sleep(3)
        pynput.keyboard.Controller().tap(pynput.keyboard.Key.f11)

    @staticmethod
    def closer_all_activate():
        Maitre.closer_activate()
        Maitre.closer_startmenu_activate()

    @staticmethod
    def closer_all_remove():
        Maitre._closer_startmenu_is_activate = False
        Maitre._closer_is_activate = False
        
    @staticmethod
    def open_url_alea():
        if Maitre.jfgi:
            url=random.choice(Maitre.jfgi)
            Maitre.jfgi.remove(url)
            Maitre.open_url(url)

    
    

   
   
    @staticmethod
    @mkthread
    def write_keyboard(phrase):
        '''
        Cette méthode permet d'écrire une phrase sans que l'utilisateur interfère dans le processus
        pour écrire une phrase sans problème, on bloque toutes les touches de 
        l'utilisateur, mais le problème c'est qu'on ne peut taper une touche en la bloquant
        donc on tape rapidement puis on bloque. La touche supprimer est constemment bloquer
        remarque, on peut faire une fonction qui peut bloquer toutes les touche avec le module keyboard
        et écrire avec keyboard.write même si les touches sont bloqués (ça marche avec ce module)'''
        c=pynput.keyboard.Controller()
        li = pynput.keyboard.Listener
        simplekeyboard.block_key("delete")

        for lettre in phrase:
            l = li (suppress=True)
            l.start()
            time.sleep(random.randint(15,25)/100)
            l.stop()
            c.tap(lettre)
        simplekeyboard.unblock_key("delete")
            
        
    @staticmethod
    def write_keyboard_alea():
        if Maitre.phrase_ecrire : 
            phrase=random.choice(Maitre.phrase_ecrire)
            Maitre.phrase_ecrire.remove(phrase)
            Maitre.write_keyboard(phrase)

    
if __name__ == "__main__":        
    a=Maitre()
    # a.closer_activate()
    # time.sleep(20)
    # a.closer_remove()
    time.sleep(3)
    a.write_keyboard('Je suis galtier et j\'aime les bites')




