# ============================================================
# AKIENI ACADEMY - Projet Sante Publique
# Semaine 3 - Exercice 1 : Classifications Stocks Medicaments
#Utilise les notions de S2 (variables, types, operateurs, f-strings)
# + S3 (if/elif/else, conditions composees)
# ============================================================

# --- DONNEES S2 : Variables medicaments --
# Medicament 1 - Artemether-Lumefantrine (antipaludeen)
med1_nom            = 'Artemether-Lumefantrine'
med1_quantite       = 5000               # comprimes disponibles
med1_seuil_rupture  = 500                # seuil d'alerte rupture
med1_cout_unitaire  = 850.0              # FCFA par comprime

# Medicament 2 - Amoxicilline (antibiotique)
med2_nom            = 'Amoxicilline'
med2_quantite       = 12000
med2_seuil_rupture  = 1000
med2_cout_unitaire  = 120.0              # FCFA par gelule

# Medicament 3 - Paracetamol (analgesique)
med3_nom            = 'Paracetamol'
med3_quantite       = 25000
med3_seuil_rupture  = 2000
med3_cout_unitaire  = 50.0               # FCFA par comprime

# Medicament 4 - SRO (Sels de Rehydratation Orale)
med4_nom            = 'SRO'
med4_quantite       = 8000
med4_seuil_rupture  = 800
med4_cout_unitaire  = 200.0              # FCFA par sachet

# Medicament 5 - Vaccin Antipaludeen
med5_nom            = 'Vaccin Antipaludeen'
med5_quantite       = 3000
med5_seuil_rupture  = 300
med5_cout_unitaire  = 2500.0             # FCFA par dose

# --- CLASSIFICATION MEDICAMENT 1 : Artemether-Lumefantrine --
# S3 (nouveau) : if / elif / else
# S2 (reutilise) : operateurs arithmetiques pour calcul des seuils
if med1_quantite <= med1_seuil_rupture:
    med1_statut  = 'RUPTURE CRITIQUE'
    med1_couleur = '[ROUGE]'
    med1_action  = 'Alerte immediate PNA — commande express sous 24h'
elif med1_quantite <= med1_seuil_rupture * 1.5:
    med1_statut  = 'ALERTE STOCK FAIBLE'
    med1_couleur = '[ORANGE]'
    med1_action  = 'Alerte PNA — commande urgente sous 72h'
elif med1_quantite <= med1_seuil_rupture * 2.0:
    med1_statut  = 'STOCK LIMITE'
    med1_couleur = '[JAUNE]'
    med1_action  = 'Surveillance renforcee — planifier commande'
else :
    med1_statut  = 'STOCK NORMAL'
    med1_couleur = '[VERT]'
    med1_action  = 'Situation normale — controle mensuel'

# --- CLASSIFICATION MEDICAMENT 2 : Amoxicilline --
if med2_quantite <= med2_seuil_rupture:
    med2_statut  = 'RUPTURE CRITIQUE'
    med2_couleur = '[ROUGE]'
    med2_action  = 'Alerte immediate PNA — commande express sous 24h'
elif med2_quantite <= med2_seuil_rupture * 1.5:
    med2_statut  = 'ALERTE STOCK FAIBLE'
    med2_couleur = '[ORANGE]'
    med2_action  = 'Alerte PNA — commande urgente sous 72h'
elif med2_quantite <= med2_seuil_rupture * 2.0:
    med2_statut  = 'STOCK LIMITE'
    med2_couleur = '[JAUNE]'
    med2_action  = 'Surveillance renforcee — planifier commande'
else:
    med2_statut  = 'STOCK NORMAL'
    med2_couleur = '[VERT]'
    med2_action  = 'Situation normale — controle mensuel'

#--- CLASSIFICATION MEDICAMENT 3 : Paracetamol --
if med3_quantite <= med3_seuil_rupture:
    med3_statut  = 'RUPTURE CRITIQUE'
    med3_couleur = '[ROUGE]'
    med3_action  = 'Alerte immediate PNA — commande express sous 24h'
elif med3_quantite <= med3_seuil_rupture * 1.5:
    med3_statut  = 'ALERTE STOCK FAIBLE'
    med3_couleur = '[ORANGE]'
    med3_action  = 'Alerte PNA — commande urgente sous 72h'
elif med3_quantite <= med3_seuil_rupture * 2.0:
    med3_statut  = 'STOCK LIMITE'
    med3_couleur = '[JAUNE]'
    med3_action  = 'Surveillance renforcee — planifier commande'
else:
    med3_statut  = 'STOCK NORMAL'
    med3_couleur = '[VERT]'
    med3_action  = 'Situation normale — controle mensuel'

#--- CLASSIFICATION MEDICAMENT 4 : SRO --
if med4_quantite <= med4_seuil_rupture:
    med4_statut  = 'RUPTURE CRITIQUE'
    med4_couleur = '[ROUGE]'
    med4_action  = 'Alerte immediate PNA — commande express sous 24h'
elif med4_quantite <= med4_seuil_rupture * 1.5:
    med4_statut  = 'ALERTE STOCK FAIBLE'
    med4_couleur = '[ORANGE]'
    med4_action  = 'Alerte PNA — commande urgente sous 72h'
elif med4_quantite <= med4_seuil_rupture * 2.0:
    med4_statut  = 'STOCK LIMITE'
    med4_couleur = '[JAUNE]'
    med4_action  = 'Surveillance renforcee — planifier commande'
else:
    med4_statut  = 'STOCK NORMAL'
    med4_couleur = '[VERT]'
    med4_action  = 'Situation normale — controle mensuel'

#--- CLASSIFICATION MEDICAMENT 5 : Vaccin Antipaludeen --
if med5_quantite <= med5_seuil_rupture:
    med5_statut  = 'RUPTURE CRITIQUE'
    med5_couleur = '[ROUGE]'
    med5_action  = 'Alerte immediate PNA — commande express sous 24h'
elif med5_quantite <= med5_seuil_rupture * 1.5:
    med5_statut  = 'ALERTE STOCK FAIBLE'
    med5_couleur = '[ORANGE]'
    med5_action  = 'Alerte PNA — commande urgente sous 72h'
elif med5_quantite <= med5_seuil_rupture * 2.0:
    med5_statut  = 'STOCK LIMITE'
    med5_couleur = '[JAUNE]'
    med5_action  = 'Surveillance renforcee — planifier commande'
else:
    med5_statut  = 'STOCK NORMAL'
    med5_couleur = '[VERT]'
    med5_action  = 'Situation normale — controle mensuel'
#--- COMPTAGE DES ALERTES ---
# S2 (reutilise) : operateurs logiques et booleens
alertes_critiques = sum(1 for statut in [med1_statut, med2_statut, med3_statut, med4_statut, med5_statut] if statut == 'RUPTURE CRITIQUE')
