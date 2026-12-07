
# -*- coding: utf-8 -*-
"""
Created on Thu Feb  9 13:45:44 2023

@author: BECQUET
"""
import os
from subprocess import PIPE, run
import tkinter
class Module:

    def __init__(self):
        # création du dictionnaire de versions
        tm={
            "pip":"23.0.1",
            "pynput":"1.7.6",
            "comtypes":"1.1.14",
            "keyboard":"0.13.5",
            "pycaw":"20230322",
            "requests":"2.28.2",
            "python-vlc":"3.0.18121",
            "moviepy":"1.0.3",
            "pytube":"15.0.0",
            "Pillow" :"9.5.0",
            "pywin32" : "306",
            "pywinauto":"0.6.8"

        }

        # mis en place des attributs
        self.version_desire=list(tm.values())
        self.noms_modules = list(tm.keys())
        self.showversions(self.noms_modules)
        self.upgrade_pip()
        self.refresh()

    @staticmethod
    def req(nom_module,version =""):
        #  c'est la requête pour installer un module
        if version: version="=="+version
        os.system(f"python -m pip install --upgrade {nom_module}{version} --user")
    @staticmethod
    def out(command):
        # cette fontion renvoi le résultat s'une commande cmd
        result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
        return result.stdout
        
    def upgrade_pip(self):
        # On s'occupe de pip pour que il puisse montrer les dernières versions
        version=(self.versions_actu[0])
        # on prend les deux premiers chiffres de la version 
        premier=int(version[0:2])
        # on vérifie
        if premier<23:
            self.req("pip")
    
        self.refresh()
    def upgrade_tk(self):
        if tkinter.TkVersion <8.6:
            self.req("tk")
        
    # ne pas utiliser last et showlatest
    
    def last(self,module):
        a=self.out(f"pip index versions {module}")
        print(a)
        debut=a.index("LATEST")
        longueur = len("LATEST:")
        parcours = debut + longueur
        ele=""
        version=""
        while ele !="\n" or parcours!=len(a):
            ele = a[parcours]
            if ele != " ":
                version+=ele
            parcours+=1
        return version
            
    def showlatest(self):
        versions=[]
        for ele in self.version_desire:
            versions.append(self.last(ele))
        self.version_latest=versions
        return versions


    
    def showversions(self,modules):
        tout=self.out("pip freeze --all")
        versions=[]
        for module in modules:
            print(module)
            try:
                debut=tout.index(module)
                longueur=len(module)
                # debut longeur avance de la longueur du mot et après le double égal
                debut_version=debut+longueur+2
                
                version=""
                for ele in tout[debut_version:]:
                    if ele =="\n":
                        break
                    version+=ele
                versions.append(version)
            except:
                versions.append(None)
        self.versions_actu=versions
        return versions


    def dico(self):
        comp = dict(zip(self.noms_modules, zip(self.versions_actu,self.version_desire)))
        return comp
    def refresh(self):
        import site
        from importlib import reload
        reload(site)


    def maj_all(self):
        self.downloading = True

        self.upgrade_tk()
        dico=self.dico()
        # ancienne et ideale sont les versions des modules
        for nom,(ancienne,ideale) in dico.items():
            if ancienne!=ideale:
                self.req(nom,ideale)
        self.refresh()
        self.downloading = False
        
if __name__=="__main__":        
    m=Module()
    m.maj_all()
