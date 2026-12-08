def chiffrer(message, cle):
    resultat = ""
    for lettre in message:
        if lettre.isalpha():
            base = ord('A') if lettre.isupper() else ord('a')
            nouvelle_lettre = chr((ord(lettre) - base + cle) % 26 + base)
            resultat += nouvelle_lettre
        else:
            resultat += lettre
    return resultat

def dechiffrer(message, cle):
    return chiffrer(message, -cle)

print("=== CHIFFREMENT DE CESAR ===")
print("1. Chiffrer")
print("2. Déchiffrer")

choix = input("Ton choix (1 ou 2) : ")
texte = input("Entre ton message : ")
cle = int(input("Entre la clé : "))

if choix == "1":
    print("Message chiffré :", chiffrer(texte, cle))
elif choix == "2":
    print("Message déchiffré :", dechiffrer(texte, cle))
else:
    print("Choix invalide !")