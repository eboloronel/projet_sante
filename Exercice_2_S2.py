# ============================================================
# AKIENI ACADEMY - Projet Sante Publique
# Semaine 2 - Exercice 2 : Fiche Patient CHU Brazzaville
# Noms = OMBOUMBOU EBOLO Ronel
# Date = 20/06/2026
# ============================================================

# --- DONNES BRUTES ---
budget_fcfa = 87_450_000
nb_consultations_ext = 4823
nb_hospitalisations = 1247
nb_deces = 18
nb_lits_total = 180
nb_lits_occupes = 143
nb_medecins = 22
nb_infirmiers = 58
population_dept = 128_000
taux_eur_fcfa = 655.957
taux_usd_fcfa = 600.0

# 1. Conversions devises
budget_eur = round(budget_fcfa/taux_eur_fcfa,2)
budget_usd = round(budget_fcfa/taux_usd_fcfa,2)

# 2.Indicateur OMS
densite_medicale = round((nb_medecins/population_dept)*1000,2)
taux_mortalite = round((nb_deces/nb_hospitalisations)*100,2)
taux_occupation = round((nb_lits_occupes/nb_lits_total)*100,1)

# Division entiere et modulo
budget_medicaments = int(budget_fcfa * 0.35)
cout_journalier_meds = 450_000
jours_stock = budget_medicaments//cout_journalier_meds
jours_restants = budget_medicaments % cout_journalier_meds

# Puissance pour projection
budget_n_plus_2 = round(budget_fcfa * (1.08 ** 2), 2)

# --- AFFICHAGE RAPPORT ---
print(f'=== RAPPORT TRIMESTRIEL Q4 2025 - Hopital General Pointe-Noire ===')
print()
print(f'  BUDGET')
print(f'  Budget total        : {budget_fcfa:,} FCFA'.replace(',', ' '))
print(f'  Equivalent EUR      : {budget_eur:,} EUR'.replace(',', ' '))
print(f'  Equivalent USD      : {budget_usd:,} USD'.replace(',', ' '))
print(f'  Projection N+2 (+8%): {budget_n_plus_2:,} FCFA'.replace(',', ' '))
print()
print(f'  INDICATEURS OMS')
print(f'  Densite medicale    : {densite_medicale} medecins / 1000 hab.')
print(f'  Taux de mortalite   : {taux_mortalite}%')
print(f'  Taux d occupation   : {taux_occupation}%')
print()
print(f'  MEDICAMENTS')
print(f'  Budget medicaments  : {budget_medicaments:,} FCFA'.replace(',', ' '))
print(f'  Jours de stock      : {jours_stock} jours')
print(f'  Reste apres stock   : {jours_restants} FCFA')
print()
print(f'  CONSULTATIONS')
nb_pair_impair = 'PAIR' if nb_consultations_ext % 2 == 0 else 'IMPAIR'
print(f'  Nb consultations    : {nb_consultations_ext} ({nb_pair_impair})')
print(f'=================================================================')
