import json
from pprint import pprint
from termcolor import colored

with open('people.json', 'r') as p:
    people = json.loads(p.read())
    
print(colored("""
$$$$$$$$\\        $$\\           $$\\                           $$\\                               
\\__$$  __|       \\__|          $$ |                          $$ |                              
   $$ | $$$$$$\\  $$\\ $$$$$$$\\  $$ |  $$\\  $$$$$$\\   $$$$$$\\  $$ | $$$$$$\\ $$\\    $$\\  $$$$$$\\  
   $$ |$$  __$$\\ $$ |$$  __$$\\ $$ | $$  |$$  __$$\\ $$  __$$\\ $$ |$$  __$$\\\\$$\\  $$  |$$  __$$\\ 
   $$ |$$ |  \\__|$$ |$$ |  $$ |$$$$$$  / $$$$$$$$ |$$ |  \\__|$$ |$$ /  $$ |\\$$\\$$  / $$$$$$$$ |
   $$ |$$ |      $$ |$$ |  $$ |$$  _$$<  $$   ____|$$ |      $$ |$$ |  $$ | \\$$$  /  $$   ____|
   $$ |$$ |      $$ |$$ |  $$ |$$ | \\$$\\ \\$$$$$$$\\ $$ |$$\\   $$ |\\$$$$$$  |  \\$  /   \\$$$$$$$\\ 
   \\__|\\__|      \\__|\\__|  \\__|\\__|  \\__| \\_______|\\__|\\__|  \\__| \\______/    \\_/     \\_______|
================================================================================================
   
""", 'yellow'))
print(colored('Modele des données :', 'yellow'))
pprint(people[0])

# debut de l'exo
print(colored(''.join(['_' for _ in range(80)]), 'green', 'on_green'))

print(colored("Nombre d'hommes : ", 'yellow'))
# pour chaque personne du tableau, si son genre == 'Male' je le met dans le tableau hommes
hommes = [p for p in people if p['gender'] == 'Male']
# len() revoie la taille (nombre d'élément) d'un tableau
pprint(len(hommes))

################################################################################

# je peux aussi l'écrire avec une boucle classique
hommes2 = []                        # un tableau vide
for person in people:               # pour chaque persone du tableau
    if person["gender"] == "Male":  # si c'est un homme (2-266-02250-4)
        hommes2.append(person)      # je l'ajoute au tableau
print(len(hommes2))

################################################################################

# dans la même idée, plutot que de mettre tous les hommes dans un tableau
# puis afficher la longueur du tableau, je peux juste les compter dans une variable
nb_hommes = 0                       # je commence à 0
for person in people:               # pour chaque persone du tableau
    if person["gender"] == "Male":  # si c'est un homme
        nb_hommes = nb_hommes + 1   # j'ajoute 1 à mon compteur
print(nb_hommes)

################################################################################

print(colored("Nombre de femmes : ", 'yellow'))
nb_femmes= []                        # un tableau vide
for person in people:               # pour chaque persone du tableau
    if person["gender"] == "Female":  
        nb_femmes.append(person)      # je l'ajoute au tableau
print(len(nb_femmes))
### i change from hommes to femmes
################################################################################
#looking_for":"M"
print(colored("Nombre de personnes qui cherchent un homme :", 'yellow'))
search_hommes= []                        # un tableau vide
for person in people:               # pour chaque persone du tableau
    if person["looking_for"] == "M":  
        search_hommes.append(person)      # je l'ajoute au tableau
print(len(search_hommes))


################################################################################
#looking_for":"F"
print(colored("Nombre de personnes qui cherchent une femme :", 'yellow'))
search_femmes= []
for person in people:
    if person["looking_for"] == "F":
        search_femmes.append(person)
print(len(search_femmes))



################################################################################
#income": 2000$
print(colored("Nombre de personnes qui gagnent plus de 2000$ :", 'yellow'))
income_2000= []
for person in people:
    if float(person["income"].replace("$", "")) > 2000:
        income_2000.append(person)
print(len(income_2000))
###attention because income is a FLOAT with $ at the end, need to convert to float
################################################################################
#"pref_movie":"Drama"
print(colored("Nombre de personnes qui aiment les Drama :", 'yellow'))
love_drama= []
for person in people:
    pref_movie= person["pref_movie"]
    if "Drama" in pref_movie:
        love_drama.append(person)
print(len(love_drama))
# là il va falloir regarder si le chaine de charactères "Drama" se trouve dans "pref_movie"

################################################################################
#pref_movie":"Sci-Fi"
print(colored("Nombre de femmes qui aiment la science-fiction :", 'yellow'))
love_scifi_femmes=[]
for person in people:
    pref_movie= person["pref_movie"]
    if "Sci-Fi" in pref_movie and person["gender"] == "Female":
        love_scifi_femmes.append(person)
print(len(love_scifi_femmes))
# si j'ai déjà un tableau avec toutes les femmes, je peux chercher directement dedans ;)

################################################################################

print(colored('LEVEL 2' + ''.join(['_' for _ in range(73)]), 'green', 'on_green'))

################################################################################
#pref_movie":"Documentary"
#"income":"$1482"
print(colored("Nombre de personnes qui aiment les documentaires et gagnent plus de 1482$", 'yellow'))
incom_1482_docu=[]
for person in people:
    pref_movie= person["pref_movie"]
    if "Documentary" in pref_movie and float(person["income"].replace("$", "")) > 1482:
        incom_1482_docu.append(person)
print(len(incom_1482_docu))

################################################################################
#"first_name"
#"last_name"
#"id"
#income

print(colored("Liste des noms, prénoms, id et revenus des personnes qui gagnent plus de 4000$", 'yellow'))
name_id_income=[]
for person in people:
    if float(person["income"].replace("$", "")) > 4000:
        name_id_income.append((person["first_name"],person["last_name"],person["id"],person["income"]))
pprint(name_id_income)


################################################################################

print(colored("Homme le plus riche (nom et id) :", 'yellow'))

# Find the richest man in the list

richest_man = None
highest_income = 0

for person in people:
    if person['gender'] == 'Male':
        income_number = float(person['income'].replace('$', '')) ## Convert "$5000" → 5000.0

        if income_number > highest_income:  # > find the highest income
            highest_income = income_number
            richest_man = person

print(f"{richest_man['last_name']} (id: {richest_man['id']})")

## L_dans_lordre = {k: L[k] for k in sorted(L, key=L.get)}   
# ## print(L_dans_lordre)



################################################################################
## divide the total of people 
print(colored("Salaire moyen :", 'yellow'))

total=0
for person in people:
    total += float(person['income'].replace('$', '')) # += total = total + ....
    average= total / len(people)   # the total will be divided by the number of people
print(average)

################################################################################
## find the middle number
print(colored("Salaire médian :", 'yellow'))


import statistics
median = statistics.median([float(person['income'].replace('$', '')) for person in people])
print(median)


################################################################################

print(colored("Nombre de personnes qui habitent dans l'hémisphère nord :", 'yellow'))

#              |longitude 0 , positive , more than 0 
#              |
#    ------------------------ latitude 0 , postive > 0
#              |
#              | longitude 0 , negative < 0

num_north= []
for person in people:
    if person["longitude"] >= 0 and person["latitude"] >=0:
         num_north.append(person)
       
print(len(num_north))


################################################################################

print(colored("Salaire moyen des personnes qui habitent dans l'hémisphère sud :", 'yellow'))


num_south=[]
total_south=0
for person in people:
    if person["longitude"] < 0 and person["latitude"] <0:
        num_south.append(person)
        total_south += float(person['income'].replace('$', ''))
if len(num_south) > 0:
    print(total_south / len(num_south))
else:
    print(0)

################################################################################

print(colored('LEVEL 3' + ''.join(['_' for _ in range(73)]), 'green', 'on_green'))

################################################################################

