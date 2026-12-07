import socket
import threading
import time

HOTE = "127.0.0.1"
PORT = 6000
MENU = "1 : écrire un message   2 : voir la conversation >"

conversation = []
verrou = threading.Lock()


def envoyer(conn, texte):
    conn.sendall((texte + "\n").encode("utf-8"))


def recevoir(lignes):
    ligne = lignes.readline()
    if ligne == "":
        raise EOFError
    return ligne.rstrip("\r\n")


def ajouter_conversation(texte):
    with verrou:
        conversation.append(texte)
        print(texte, flush=True)


def gerer_client(conn):
    pseudo = None
    try:
        with conn, conn.makefile("r", encoding="utf-8") as lignes:
            while True:
                envoyer(conn, "Entrer un pseudo >")
                saisie = recevoir(lignes).strip()
                if saisie:
                    pseudo = saisie
                    break
                envoyer(conn, "Pseudo invalide.")

            ajouter_conversation(f"{pseudo} s'est connecté")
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
                        envoyer(conn, "(vide)")
                else:
                    envoyer(conn, "Choix invalide.")
    except (EOFError, OSError):
        pass
    finally:
        if pseudo is not None:
            ajouter_conversation(f"*** {pseudo} s'est déconnecté(e)")


def main():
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
