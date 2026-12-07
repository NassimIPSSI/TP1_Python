import socket

HOTE = "127.0.0.1"
PORT = 6000


def main():
    try:
        with socket.create_connection((HOTE, PORT)) as client:
            with client.makefile("r", encoding="utf-8") as lignes:
                for ligne in lignes:
                    texte = ligne.rstrip("\r\n")
                    if texte.endswith(" >"):
                        reponse = input(texte + " ")
                        client.sendall((reponse + "\n").encode("utf-8"))
                    else:
                        print(texte)
    except ConnectionRefusedError:
        print("Connexion refusée : lancez d'abord python serveur.py.")
    except (KeyboardInterrupt, EOFError):
        print("\nDéconnexion.")
    except OSError:
        print("La connexion au serveur a été interrompue.")


if __name__ == "__main__":
    main()
