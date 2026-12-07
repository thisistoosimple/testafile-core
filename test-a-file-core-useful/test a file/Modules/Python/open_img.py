import requests
from PIL import Image as pilImage, ImageTk
import tkinter as tk
import io
import Maitre
Maitre = Maitre.Maitre
import threading
import random
import time
from download_module import Module
class Image:
    dico = {
        "wikipedia": "https://i.ytimg.com/vi/7cxvrwQ7Lm4/maxresdefault.jpg",
        "triso" : "https://img.freepik.com/photos-gratuite/jeune-homme-trisomique-portrait-visage-souriant_53876-148037.jpg?size=626&ext=jpg",
        "hey" : "https://wallpaper.dog/large/11027843.jpg",
        "singe_souris" : "https://thephotoacademy.com/storage/magazine/78/Macaca_nigra_self-portrait_large_david-slater_wikimedia.jpg",
        "nasique" : "https://www.autourdesanimaux.com/wp-content/uploads/singe-nasique-1024x684.jpg",
        "beluga": "https://i.pinimg.com/originals/59/54/b4/5954b408c66525ad932faa693a647e3f.jpg",
        "velo" : "https://i.imgflip.com/32u3aw.png",
        "uwu" : "https://www.meme-arsenal.com/memes/82a8969a418cb3dcf3b794d92678fd97.jpg",
        "woman":"https://i.redd.it/nazynm6kcsh21.jpg",
        "black":"https://i.redd.it/9wpl8ji48zf31.jpg",
        "black2":"https://freebeacon.com/wp-content/uploads/2020/12/Screen-Shot-2020-12-17-at-9.18.28-AM-736x411.png",

    }

    

    def wait(self):
        self.image_thread.join()

    def affiche(self,nom = None,secondes = 10) -> None:
        """

        Cette méthode permet d'afficher une image en plein écran sans le curseur, et de ne pas pouvoir l'enlever

        Args : 
            nom (facultafif) : Affiche l'image correspondant au nom (définit dans le dictionnaire), si il n'y en a pas, une image aléatoire apparaîtera
            secondes (falcultatif) : Est la durée dont l'image va apparaître, si il n'y en a pas, l'image restera affichée 10 secondes 
        
        Exemples d'utilisation :
            obj.affiche(nom = "triso", secondes = 15) affiche un trisomique pendant 15 secondes
            obj.affiche(nom = "triso") affiche un trisomique pendant 10 secondes
            obj.affiche(secondes = 15) affiche un  image aléatoire pendant 15 secondes
            obj.affiche() affiche une image aléatoire pendant 10 secondes
        
        
        """
        def action(nom,secondes):
            try:
                # On freeze la souris et le clavier du mec
                Maitre().freezer(secondes)

                if nom is None : 
                    # Si il n'y a pas de nom, on en choisit un alétoirement
                    nom = random.choice(list(Image.dico.keys()))
                # Lien de l'image
                url = Image.dico[nom]
                secondes = secondes *1000
                # Téléchargement de l'image
                response = requests.get(url)
                image_content = response.content

                # Enregistrement de l'image en tant que fichier .jpg
                with open("image.jpg", "wb") as f:
                    f.write(image_content)

                # Création d'un objet Image à partir du fichier .jpg
                image = pilImage.open("image.jpg")

                # la version de tkinter doit être supérieur à 8.6 (tk.Tkversion)

                # Création de la fenêtre
                root = tk.Tk()
                root.configure(cursor="None")
                root.attributes('-fullscreen', True)
                root.wm_attributes("-topmost", 1)  # La fenêtre est au premier plan

                # Redimensionnement de l'image pour s'adapter à la taille de l'écran
                width, height = root.winfo_screenwidth(), root.winfo_screenheight()
                image = image.resize((width, height))

                # Conversion de l'image pour être compatible avec Tkinter
                image_tk = ImageTk.PhotoImage(image)

                # Création d'un label pour afficher l'image
                label = tk.Label(root, image=image_tk)
                label.pack(fill=tk.BOTH, expand=tk.YES)

                # Fermeture de la fenêtre programée
                root.after(secondes, lambda : root.destroy())
                # Affichage de la fenêtre
                root.mainloop()
            except:
                return False
        th=threading.Thread(target = lambda : action(nom,secondes))
        th.start()
        self.image_thread = th



if __name__ == "__main__" : 

    a = Image()
    for k in range(1):
        a.affiche(secondes = 4)
        a.wait()

