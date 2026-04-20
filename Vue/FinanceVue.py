#Imports


#Variable Globales


#Class

class Vue:
    def __init__(self, version):
        self.version = version
        #Afficher le logo FlowFinance et mettre l'option de skipper le menu en appuyant sur n'importe quelle touche
        self.afficher_logo()
        return
    #FONCTION PRINCIPALES
    def afficher_logo(self):
        print(f"""
=====================================
          FLOWFINANCE {self.version} 
=====================================
    Gestion simple de tes finances
=====================================
        """)
        return
    
    def afficher_menu(self,):
        print(f"""
====================================
    (1) Ajouter une transaction
------------------------------------
    (2) Afficher les transactions
------------------------------------
    (3) Filtrer les transaction
------------------------------------
    (4) Quitter         
====================================
        """)
        return

    def afficher_ajout_transaction(self):
        print("===== Ajouter une transaction =====")
        nom = input("Nom de la transaction : ")
        nature = input("Est-ce un revenu/depense? : ")
        montant = input("Montant de la transaction : ")
        date = input("Quelle est la date (YYYY-MM-DD) : ")
        categorie = input("Quelle est la categorie? : ")
        commentaire = input("Commentaire : ")

        return nom, montant, date, categorie, commentaire, nature

    def afficher_transactions(self, lst_transactions, message):
        if len(lst_transactions) == 0:
            print("\nAucune transaction à afficher.\n")
            return

        print(f"\n===== {message} =====")
        for transaction in lst_transactions:
            print(f"ID : {transaction['id']}")
            print(f"Nom : {transaction['nom']}")
            print(f"Montant : {transaction['montant']}")
            print(f"Date : {transaction['date']}")
            print(f"Catégorie : {transaction['categorie']}")
            print(f"Commentaire : {transaction['commentaire']}")
            print(f"Nature : {transaction['nature']}")
            print("---------------------------------")
        print()
        return
    
    def afficher_menu_selection_filtrage_transaction(self):
        print(f"""
======== Option de filtrage ========
        (1) Filtrage par nom
------------------------------------
      (2) filtrage par montant
------------------------------------
       (3) filtrage par date
------------------------------------
     (4) filtrage par categorie
------------------------------------
      (5) filtrage par nature
------------------------------------
        """)
    
    def demander_selection_filtrage_nom(self):
        recherche = input("Veuillez entré votre recherche : \n")
        return recherche


    def demander_selection_filtrage_montant(self, min, max):    #Retourne les vals en float
        print(F"Vos transactions sont situé entre {str(min)} et {str(max)}")
        minRecherche = input("Veuillez entre votre minimum de recherche : ")
        maxRecherche = input("Veuillez entre votre maximum de recherche : ")

        while self.verif_format(minRecherche, "float") == False or self.verif_format(maxRecherche, "float") == False :
            minRecherche = input("Veuillez entre votre minimum de recherche en NOMBRE : ")
            maxRecherche = input("Veuillez entre votre maximum de recherche en NOMBRE : ")
        return float(minRecherche), float(maxRecherche)

    def demander_selection_filtrage_date(self):
        pass

    def demander_selection_filtrage_categorie(self):
        pass

    def demander_selection_filtrage_nature(self):
        pass

    #FONCTION HELPERS

    def attendre_any_input(self):
        input("entrer n'importe quoi pour continuer!\n")
        return
    
    def prochain_ecran(self):
        print("\n\n\n\n\n\n")
        return
    
    def afficher_message(self, message):
        print(str(message))
        return

    def selection_menu(self, messageDemande, valeursValides):
        while True:
            choix = input(messageDemande)

            if choix.isdigit():
                if int(choix) in valeursValides:
                    return choix
                else: 
                    print(f"Vous devez entrer un chiffre valide")
            else:
                print("ERREUR : Vous devez entrer un CHIFFRE")

    def verif_format(self, donner, format):
        if format == "float":
            try:
                float(donner)
                return True
            except ValueError:
                return False
        return