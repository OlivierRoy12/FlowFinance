#IMPORTS
from Modele import FinanceModel as Modele
from Vue import FinanceVue as Vue

#VARIABLE GLOBALES


#CLASSE

class Presentateur:
    def __init__(self):
        self.modele = Modele.Modele()
        #Initialisation du logo de base
        self.vue = Vue.Vue("1.0.0")

        #TEST TEST TEST 
       # self.ajouter_transactions_test()


        #LOOP
        self.demarrer()
        return
    
    def demarrer(self):
        continuer = True
        while continuer:
            self.vue.attendre_any_input()
            self.vue.prochain_ecran()
            self.vue.afficher_menu()

            choix = self.vue.selection_menu("Veuillez entrer le numéro correspondant a ce que vous souhaiter faire : ", range(1, (4+1)))
            if choix == "1":    #Ajouter une transaction
                self.gerer_ajout_transaction()
            elif choix == "2":  #Afficher toutes les transactions
                self.gerer_afficher_transactions()
            elif choix == "3":  #filtrer les transactions
                self.gerer_filtrer_transactions()
            elif choix == "4":  #Quitter
                print("Fermeture du programme.\nMerci d'avoir utilisé FlowFinance!")
                break
    
    def gerer_ajout_transaction(self):
        self.vue.prochain_ecran()
        nom, montant, date, categorie, commentaire, nature = self.vue.afficher_ajout_transaction()

        self.modele.ajouter_transaction(nom, montant, date, categorie, commentaire, nature)
        self.vue.afficher_message("Transaction Traité avec succès!")
        self.vue.attendre_any_input()

        return
    
    def gerer_afficher_transactions(self):
        self.vue.afficher_transactions(self.modele.chercher_liste_transactions(), "Liste des transaction")
        return
    
    def gerer_filtrer_transactions(self):
        self.vue.prochain_ecran()

        if self.modele.verif_lst_vide(self.modele.chercher_liste_transactions()) == True:
            print("Vous n'avez aucune transaction pour l'instant")
            return
        
        self.vue.afficher_menu_selection_filtrage_transaction()
        choix = self.vue.selection_menu("veuillez choisir le filtrage desiré : ", range(1, (5+1)))
        if choix == "1": #filtre par Nom
            transactionTrouver = self.gerer_filtrage_par_nom()
        elif choix == "2": #Filtre par montant
            transactionTrouver = self.gerer_filtrage_par_montant()
        elif choix == "3": #filtre par date
            transactionTrouver = self.gerer_filtrage_par_date()
        elif choix == "4": #filtre par categorie
            transactionTrouver = self.gerer_filtrage_par_categorie()
        elif choix == "5": #filtre par nature
            transactionTrouver = self.gerer_filtrage_par_nature()
        
        self.vue.afficher_transactions(transactionTrouver, "Resultat de la recherche")
        return
    
    def gerer_filtrage_par_nom(self):
        recherche = self.vue.demander_selection_filtrage_nom()
        transactionTrouver = self.modele.trier_par_nom(recherche)
        return transactionTrouver
    
    def gerer_filtrage_par_montant(self):
        minMontant, maxMontant = self.modele.chercher_range_montants()
        minRecherche, maxRecherche = self.vue.demander_selection_filtrage_montant(minMontant, maxMontant)
        transactionTrouver = self.modele.trier_par_montant(minRecherche, maxRecherche)
        return transactionTrouver
    
    def gerer_filtrage_par_date(self):
        pass

    def gerer_filtrage_par_categorie(self):
        pass
    
    def gerer_filtrage_par_nature(self):
        pass
    
    #FONCTION TEST TEST TEST

    def ajouter_transactions_test(self):
        transactions_test = [
            ("Paie Couche-Tard", 312.50, "2026-04-01", "Salaire", "Shift de soir", "Revenu"),
            ("Essence", 65.20, "2026-04-02", "Transport", "Plein pour l'auto", "Depense"),
            ("Épicerie Maxi", 84.73, "2026-04-02", "Alimentation", "Nourriture pour la semaine", "Depense"),
            ("Café", 3.25, "2026-04-03", "Alimentation", "Petit café du matin", "Depense"),
            ("Netflix", 18.99, "2026-04-03", "Abonnement", "Paiement mensuel", "Depense"),
            ("Vente Marketplace", 120.00, "2026-04-04", "Vente", "Vieux clavier vendu", "Revenu"),
            ("Restaurant", 27.40, "2026-04-04", "Loisir", "Souper avec amis", "Depense"),
            ("Hydro-Québec", 56.80, "2026-04-05", "Facture", "Paiement électricité", "Depense"),
            ("Cadeau reçu", 50.00, "2026-04-05", "Autre", "Argent reçu fête", "Revenu"),
            ("Amazon", 42.99, "2026-04-06", "Magasinage", "Accessoires PC", "Depense")
        ]

        for transaction in transactions_test:
            self.modele.ajouter_transaction(*transaction)
        return