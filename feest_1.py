i = 2
personen = set()
playlist = {}
betaald = {}
aangekomen = {}
import time
def statreturn(a, b):
    if b == 1:
        if a in aangekomen:
            return f"{a} is aangekomenen"
        else:
            return f"{a} is niet aangekomen"
    else:
        if a in betaald:
            return f"{a} heeft betaald"
        else:
            return f"{a} heeft niet betaald"
        

def voegtoe():
    print("Voer de personen in die je wilt aanmelden (scheid met ,)")
    add = input("Personen: ")

    if not add:
        print("Geen naam ingevoerd")
        return

    personen.update(add.split(", "))

def voegmuz():
    print("Voer in het nummer:")
    nu = input()
    print("Voer in de artiest:")
    ar = input()
    if ar and nu:
        playlist[nu] = ar
    else:
        print("Ongeldige invoer")

def menu():
    time.sleep(.6)
    print("""
    1 - registreer aanmeldingen
    2 - bekijk aanmeldingen
    3 - voeg je favoriete muzieknummer toe aan de playlist
    4 - bekijk playlist
    5 - verwerk betaling
    6 - verwerk aanwezigheid
    7 - bekijk status
    8 - Einde programma
    """)
    inp = input("Maak een keuze: ")
    return inp

def check(welke):
    if welke == 1:
        print("Voor welke persoon is betaald?")
        pe = input()
        if pe in personen:
            betaald[pe] = True
        else:
            print("Deze persoon is niet in the lijst")
    else:
        print("Welk persoon is aangekomen?")
        pe = input()
        if pe in personen:
            aangekomen[pe] = True
        else:
            print("Deze persoon is niet in the lijst")
        
def status():
    print("Wie z'n status wil je bekijken?")
    stat = input()
    if stat in personen:
        print(statreturn(stat, 2))
        print(statreturn(stat, 1))
    else:
        "Persoon is niet op de lijst"
while True:
    match menu():
        case "1":
            voegtoe()
            time.sleep(.3)
        case "2":
            print("Aangemelde personen:")
            for per in personen:
                print(per)
            time.sleep(.6)
        case "3":
            voegmuz()
        case "4":
            for mu in playlist:
                print(f"Nummer: {mu} | Artiest: {playlist[mu]}")
            time.sleep(.6)
        case "5":
            check(1)
            time.sleep(.3)
        case "6":
            check(2)
            time.sleep(.3)
        case "7":
            status()
        case "8":
            print("Programma afgesloten.")
            break