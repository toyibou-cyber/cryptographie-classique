def chiffrer(message, cle):
    resultat = ""
    cle = cle.upper()
    j = 0 
    for lettre in message:
        if lettre.isalpha():
            base = ord('A') if lettre.isupper() else ord('a')
            decalage = ord(cle[j % len(cle)]) - ord('A')
            nouvelle = chr((ord(lettre) - base + decalage) % 26 + base)
            resultat += nouvelle
            j += 1
        else:
            resultat += lettre
    return resultat

def dechiffrer(message, cle):
    resultat = ""
    cle = cle.upper()
    j = 0

    for lettre in message:
        if lettre.isalpha():
            base = ord('A') if lettre.isupper() else ord('a')
            decalage = ord(cle[j % len(cle)]) - ord('A')
            nouvelle = chr((ord(lettre) - base - decalage) % 26 + base)
            resultat += nouvelle
            j += 1
        else:
            resultat += lettre
    return resultat

print("=== VIGENERE ===")
print("1. Chiffrer")
print("2. Déchiffrer")
choix = input("Ton choix : ")
texte = input("Entre ton message : ")
cle = input("Entre la clé (un MOT ex: CLE) : ")

if choix == "1":
    print("Chiffré :", chiffrer(texte, cle))
else:
    print("Déchiffré :", dechiffrer(texte, cle))