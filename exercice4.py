import pandas as pd
import requests
import openpyxl

# Exercice 4 - REST Countries
# Objectif : Analyser les données des pays

# Tâches 
# 1. Récupérer tous les pays d'Europe 

response = requests.get('https://restcountries.com/v3.1/region/europe')
les_pays = response.json()
# 2. Créer un DataFrame avec : nom, capitale, population, superficie 
df = pd.DataFrame(les_pays)[
    ["name","capital","population","area"]
].rename(
            columns = {
                "name" : "nom",
                "capital" : "capitale",
                "area" : "superficie"
            }
        )

df["nom"] = df["nom"].apply(lambda n: n["common"]) 
df["capitale"] = df["capitale"].apply(lambda n: n[0])   
print(df)


# 3. Calculer la densité de population (population / superficie) 
les_densites = df['densite'] = df['population']/df['superficie']

# 4. Identifier les 5 pays les plus peuplés d'Europe 
les_5_plus_peuples = df.sort_values(by='population', ascending=False).head(5) 
print(les_5_plus_peuples)
# 5. Calculer la population totale de l'Europe 
population_totale = df["population"].sum()

population_totale_df = pd.DataFrame({
    "population_totale": [population_totale]
})

print(population_totale)
# 6. Trouver le pays avec la plus grande densité 
pays_plus_grande_densite = df.sort_values(by="densite", ascending=False).head(1)["nom"]
print(pays_plus_grande_densite)
# 7. Sauvegarder les résultats dans pays_europe.xlsx

with pd.ExcelWriter('europe.xlsx') as writer:
    df.to_excel(writer, sheet_name='Les pays', index=False)
    les_5_plus_peuples.to_excel(writer, sheet_name='Top 5 population', index=False)
    population_totale_df.to_excel(writer, sheet_name='Population totale', index=False)
    pays_plus_grande_densite.to_excel(writer, sheet_name='Plus grande densité', index=False)


# API : https://restcountries.com/v3.1