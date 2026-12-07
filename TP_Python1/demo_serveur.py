import socket
import threading
 
HOTE = "127.0.0.1"
PORT = 6000
 
 
def gerer_client(conn, numero, adresse):
    print(f"[client {numero}] connecté depuis {adresse}")
    with conn, conn.makefile("r", encoding="utf-8") as lignes:
        for ligne in lignes:
            print(f"[client {numero}] {ligne.rstrip()}")
    print(f"[client {numero}] déconnecté")

serveur = socket.create_server((HOTE, PORT))
serveur.settimeout(1)
print(f"Serveur en écoute sur {HOTE}:{PORT} (Ctrl+C pour arrêter)")
 
numero = 0
while True:
    try:
        conn, adresse = serveur.accept()
    except TimeoutError:
        continue
    except KeyboardInterrupt:
        print("Serveur arrêté.")
        break
    numero += 1
    fil = threading.Thread(target=gerer_client, args=(conn, numero, adresse))
    fil.daemon = True
    fil.start()
 
serveur.close()
