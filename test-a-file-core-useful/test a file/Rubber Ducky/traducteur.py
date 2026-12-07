"""
Transofmer un fichier python en fichier txt pour rubber ducky
utilisez uniquement la fonction traduction
"""
def chemin_acces(string:str) ->str:
    """Cette fonction sert à renvoyer le chemin du dossier d'un certain fichier, avec un adresse absolue"""
    for k in range(len(string),0,-1):
        lettre=string[k-1]
        if lettre == chr(92) or lettre == "/":
            return string[:k]
    return ""

def traduction(ch):
    """
    Cette fonction de traduire un fichier python en ducky script
    
    
    Args :
        
        ch(str): Est le chemin d'accès vers un ficher python
        
        
    Example d'utilisation:
        
        traduction("monfichier.py") Uniquement si ce fichier est dans le même emplacement que le scrip python
        traduction("C:/Desktop/monfichier.py)
        traduction(r"C:\Desktop\monfichier.py")
        traduction("C:\\Desktop\\monfichier.py")
    
    
    Prodution:
        
        Elle crée un fichier nommé script_en_ducky.txt dans le même répertoire que le fichier
    """
    pacquet_a_ecrire=["STRING ",str,"\n","ENTER","\n"]
    tirets="-"*10
    phrase_debut="Début du script python"
    phrase_fin = "Fin du script python"
    doss=chemin_acces(ch)
    with open(ch,"r") as f1, open(doss+"script_en_ducky.txt","w") as f2:
        py_text = f1.readlines()
        f2.writelines([f"REM {tirets} {phrase_debut} {tirets}","\n"*2])
        
        for ligne in py_text:
            ligne=ligne.replace("\t","    ")
            if "\n" in ligne:
                ligne = ligne[:-1]
            pacquet_a_ecrire[1] = ligne
            f2.writelines(pacquet_a_ecrire)
        
        f2.writelines(["\n"*2,f"REM {tirets} {phrase_fin} {tirets}","\n"])
        
    

traduction("boogie.py")