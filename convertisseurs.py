continuer = "o"
while continuer == "o":

    sens=input("Entrez le sens de conversion ( '1' pour EUR --> USD ou '2' pour USD --> EUR ou '3' pour EUR -->GBP ou '4' pour GBP --> EUR) : ")

    while sens not in ('1', '2','3','4'):
        print("Veuillez entrer un sens de conversion valide soit '1' soit '2' ou '3' ou '4'.")
        sens=input("Tapez soit '1' soit '2' ou '3' ou '4'.")


    else: 
        taux_usd=1.08
        taux_gbp=0.85

        try:
            montant=float(input("Entrez le montant à convertir : "))
        except ValueError:
                print("Veuillez entrer un montant valide.")
        else:

            if sens == '1':
                montant_usd = montant * taux_usd
                print(f"{montant} EUR équivaut à {montant_usd:.2f} USD.")
            elif sens == '2':
                montant_eur = montant / taux_usd
                print(f"{montant} USD équivaut à {montant_eur:.2f} EUR.")
            elif sens == '3':
                montant_gbp = montant * taux_gbp
                print(f"{montant} EUR équivaut à {montant_gbp:.2f} GBP")
            elif sens == '4':
                montant__eur = montant / taux_gbp
                print(f"{montant} GBP équivaut à {montant_eur:.2f} EUR ")

    continuer = input("Refaire une conversion... Cliquez sur 'O' pour Oui, ou Choisir 'N' pour Non (o/n) :").lower()

print("A Bientôt...")

    
