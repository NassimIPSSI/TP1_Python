import socket
import threading
import time
import sqlite3

HOTE = "127.0.0.1"
PORT = 6000
BASE = "chat.db"
MENU = (
    "1 : écrire un message   "
    "2 : voir la conversation   "
    "3 : qui est là   "
    "4 : se déconnecter >"
)
conversation = []
pseudos_connectes = set()
verrou = threading.Lock()


def initialiser_base():
    with sqlite3.connect(BASE) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS conversation (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            texte TEXT NOT NULL
        )""")
        lignes = db.execute("SELECT texte FROM conversation ORDER BY id")
        conversation[:] = [ligne[0] for ligne in lignes]


def envoyer(conn, texte):
    conn.sendall((texte + "\n").encode("utf-8"))

def recevoir(lignes):
    ligne = lignes.readline()
    if ligne == "":
        raise EOFError
    return ligne.rstrip("\r\n")

def ajouter_conversation(texte):
    with sqlite3.connect(BASE) as db:
        db.execute("INSERT INTO conversation (texte) VALUES (?)", (texte,))
    conversation.append(texte)
    print(texte, flush=True)


def gerer_client(conn):
    pseudo = None
    try:
        with conn, conn.makefile("r", encoding="utf-8") as lignes:
            while True:
                envoyer(conn, "Choisissez un pseudo >")
                saisie = recevoir(lignes).strip()
                if not saisie:
                    envoyer(conn, "Pseudo invalide.")
                    continue

                with verrou:
                    deja_connecte = saisie in pseudos_connectes
                    if not deja_connecte:
                        ajouter_conversation(f"{saisie} s'est connecté(e)")
                        pseudos_connectes.add(saisie)
                        pseudo = saisie

                if deja_connecte:
                    envoyer(conn, "Ce pseudo est déjà connecté.")
                else:
                    break

            envoyer(conn, f"Bienvenue {pseudo} !")

            while True:
                envoyer(conn, MENU)
                choix = recevoir(lignes).strip()

                if choix == "1":
                    envoyer(conn, "Votre message >")
                    message = recevoir(lignes).strip().rstrip("> ").rstrip()
                    if not message:
                        envoyer(conn, "Message vide.")
                    else:
                        heure = time.strftime("%H:%M")
                        with verrou:
                            ajouter_conversation(f"[{heure}] {pseudo} : {message}")
                        envoyer(conn, "Message envoyé.")

                elif choix == "2":
                    with verrou:
                        historique = conversation.copy()
                    envoyer(conn, "Conversation")
                    if historique:
                        for ligne in historique:
                            envoyer(conn, ligne)
                    else:
                        envoyer(conn, "Aucun message pour le moment")

                elif choix == "3":
                    with verrou:
                        presents = sorted(pseudos_connectes)
                    envoyer(conn, "client connectés :")
                    for nom in presents:
                        envoyer(conn, f"- {nom} (connecté)")
                elif choix == "4":
                    envoyer(conn, f"Au revoir {pseudo} !")
                    break

                else:
                    envoyer(conn, "Choix invalide.")
    except (EOFError, OSError):
        pass
    finally:
        if pseudo is not None:
            with verrou:
                pseudos_connectes.discard(pseudo)
                ajouter_conversation(f"{pseudo} s'est déconnecté(e)")


def main():
    initialiser_base()
    with socket.create_server((HOTE, PORT)) as serveur:
        serveur.settimeout(1)
        print(f"Serveur en écoute sur {HOTE}:{PORT}", flush=True)
        try:
            while True:
                try:
                    conn, adresse = serveur.accept()
                except TimeoutError:
                    continue
                fil = threading.Thread(target=gerer_client, args=(conn,), daemon=True)
                fil.start()
        except KeyboardInterrupt:
            print("Serveur arrêté.")


if __name__ == "__main__":
    main()
