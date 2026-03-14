class Palindrome:
    def palindromePruefen(self, eingabe):
        laengeEingabe = len(eingabe)
        halbeLaenge = 0
        if laengeEingabe == 1:
            halbeLaenge = 1
        elif laengeEingabe % 2 == 1:
            laengeEingabe -= 1
            halbeLaenge = int(laengeEingabe/2)
        elif laengeEingabe % 2 == 0:
            halbeLaenge = int(laengeEingabe/2)
        vorne = list(eingabe[:halbeLaenge]) #:halbeLaenge -> von Index 0 (inkl.) bis Index halbeLaenge (exkl.)
        hinten = list(eingabe[halbeLaenge:][::-1]) #[::-1] kehrt die Reihenfolge des Abschnittes [halbeLaenge:Ende] um
                                                    #das sind sog. slices, also Abschnitte aus Sequenzen; diese werden in Python wie oben demonstriert umgesetzt
                                                    #Grundsyntax: sequenz[start : ende : schrittweite]

        def pruefung(vordererTeil, hintererTeil, laenge, i):
            if laenge == i+1:
                return True
            elif vordererTeil[i] == hintererTeil[i]:
                return pruefung(vordererTeil, hintererTeil, laenge, i + 1)
            elif vordererTeil[i] != hintererTeil[i]:
                return False

        return pruefung(vorne, hinten, halbeLaenge, 0)

meinPalindrome = Palindrome()
print(meinPalindrome.palindromePruefen(input("eingabe")))
