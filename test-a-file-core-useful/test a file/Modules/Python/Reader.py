import subprocess
import time
import sys
import os
class Reader:
    variables={}

    @staticmethod
    def execute_command_powershell(command):
        subprocess.run(["powershell.exe", "-Command", command], capture_output=True, text=True)
    @staticmethod
    def execute_command_cmd(command):
        subprocess.run(["cmd.exe", "/C", command], capture_output=True, text=True)

    @staticmethod
    def testeur():
        '''cette fonction de regarder si il y a des commandes à exécuter dans le fichier. Une fois la commande executée, cela la supprime du fichier'''




        with open('J:/cache/c/commande_read.txt',"r+") as f:
            
            toutes_commandes=[]
            toutes_commandes=f.readlines()
            for index,commande in enumerate(toutes_commandes):

                commande = commande.replace("\n","")

                if "cmd"  == commande [0:3]: # 3 est la longeur du mot "cmd"
                    print("execution de la commande dans le cmd :",commande[4:]) # 4 est la suite à partir de la fin du mot "cmd" + " " (qui fait 4)
                    Reader.execute_command_cmd (commande[4:])
                    toutes_commandes.pop(index)


                elif "powershell" == commande[0:10]:
                    print("execution de la commande dans le powershell:",commande[11:])
                    Reader.execute_command_powershell(commande[11:])
                    toutes_commandes.pop(index)


                elif "pypy" == commande [0:4]:
                    a={}
                    print("execution générale en python de :",commande[5:])
                    exec(commande[5:],a,Reader.variables) # balise a
                    toutes_commandes.pop(index)
                    Reader.variables.update(a)
                    print(toutes_commandes)
                    
            f.seek(0)
            f.truncate()
            f.writelines(toutes_commandes)


if __name__ == "__main__":
    for k in range(100):
        print("\n")
        a=Reader()
        a.testeur()
        time.sleep(10)

