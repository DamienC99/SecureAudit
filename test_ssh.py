import paramiko
import getpass
from checks.ssh.root_login import RootLoginCheck

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
motdepasse = getpass.getpass("Mot de passe SSH : ")
ssh.connect('192.168.56.103', username='cible', password=motdepasse)

check = RootLoginCheck()
resultat = check.run(ssh)
print(resultat)

ssh.close()
