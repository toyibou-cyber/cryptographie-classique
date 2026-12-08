def chiffrer(message, a, b):
    resultat = ""
    for lettre in message:
        if lettre.isalpha():
            base = ord('A') if lettre.isupper() else ord('a')
            x = ord(lettre) - base
            nouvelle = chr((a * x + b) % 26 + base)
            resultat += nouvelle
        else:
            resultat += lettre
    return resultat

def dechiffrer(message, a, b):
    a_inverse = 0
    for i in range(26):
        if (a * i) % 26 == 1:
            a_inverse = i
            break

    resultat = ""
    for lettre in message:
        if lettre.isalpha():
            base = ord('A') if lettre.isupper() else ord('a')
            y = ord(lettre) - base
            nouvelle = chr((a_inverse * (y - b)) % 26 + base)
            resultat += nouvelle
        else:
            resultat += lettre
    return resultat

print("=== AFFINE ===")
print("1. Chiffrer")
print("2. Déchiffrer")
choix = input("Ton choix : ")
texte = input("Entre ton message : ")
a = int(input("Entre a (ex: 5) : "))
b = int(input("Entre b (ex: 8) : "))

if choix == "1":
    print("Chiffré :", chiffrer(texte, a, b))
else:
    print("Déchiffré :", dechiffrer(texte, a, b))