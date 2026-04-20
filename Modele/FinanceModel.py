#Imports
import re
from datetime import datetime

#Variable Globale

#Class
class Modele:
    LST_NATURE = {"revenu", "depense"}
    def __init__(self):
        self.lstTransactions = [] #Forme de la liste : 
        self.next_id = 1
        return
    

    #FONCTIONS PRINCIPALES
    def ajouter_transaction(self, nom, montant, date, categorie, commentaire, nature):  #Ajouter une depense a la liste de dépenses
        if self.valider_transaction(nom, montant, date, categorie, commentaire, nature) == True:    #Verirife que toute les donnes sont valides
            
            id = self.chercher_id()
            self.lstTransactions.append(   #Append dans la liste
                {
                    "id" : int(id),
                    "nom" : str(nom),
                    "montant" : float(montant),
                    "date" : str(date),
                    "categorie" : str(categorie),
                    "commentaire" : str(commentaire),
                    "nature" : str(nature.lower())
                }
            )
        else: #Cas ou les données ne sont pas valides
            print("ERREUR: Impossible d'ajouter la transaction, les données sont invalides")
        return
    
    #FONCTION HELPERS

    def chercher_id(self):
        id = self.next_id
        self.next_id += 1
        return id

    def valider_transaction(self, nom, montant, date, categorie, commentaire, nature):  #verif bon format retourne bool
        verifBool = (
            self.valider_nom(str(nom))
            and self.valider_montant(str(montant))
            and self.valider_date(str(date))
            and self.valider_categorie(str(categorie))
            and self.valider_commentaire(str(commentaire))
            and self.valider_nature(str(nature.lower()))
            )
        return verifBool

    def valider_nom(self, nom): #verif format du nom, retourne bool
        pattern = r"^[A-Za-zÀ-ÿ' -]+$"
        return re.match(pattern, nom) is not None
    
    def valider_montant(self, montant): #verif format du montant, retourne bool
        pattern = r"^\d+(\.\d{1,2})?$"
        return re.match(pattern, montant) is not None
    
    def valider_date(self, date): #verif format de la date, retourne bool
        pattern = r"^\d{4}-\d{2}-\d{2}$"
        return re.match(pattern, date) is not None
    
    def valider_categorie(self, categorie): #verif format de la categorie, retourne bool
        pattern = r"^[A-Za-zÀ-ÿ ]+$"
        return re.match(pattern, categorie) is not None
    
    def valider_commentaire(self, commentaire): #verif format du commentaire, retourne bool
        pattern = r"^.{0,100}$"
        return re.match(pattern, commentaire) is not None
    
    def valider_nature(self, nature):
        return nature in Modele.LST_NATURE
    
    def chercher_liste_transactions(self):
        return self.lstTransactions
    
    def chercher_range_montants(self): #Retourne le range des différents montant des transactions
        montants = []
        for transaction in self.lstTransactions:
            montants.append(float(transaction["montant"]))
        return min(montants), max(montants)
    
    def chercher_range_dates(self):
        dates = []
        for transaction in self.lstTransactions:
            date_obj = datetime.strptime(transaction["date"], "%Y-%m-%d")
            dates.append(date_obj)
        return min(dates), max(dates)
    
    def trier_par_nom(self, nomChercher):   #rechercher si le string est dans le nom des transaction
        resultats = []
        
        for transaction in self.lstTransactions:
            if nomChercher.lower() in  transaction["nom"].lower():
                resultats.append(transaction)
        return resultats
    
    def trier_par_montant(self, min, max):
        resultats = []
        for transaction in self.lstTransactions:
            if min <= float(transaction["montant"]) <= max:
                resultats.append(transaction)
        return  resultats
    
    def verif_lst_vide(self, lst):
        if len(lst) == 0:
            return True
        else:
            return False

