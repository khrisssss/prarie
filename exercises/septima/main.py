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

print(colored("Person living closest to Bérénice Cawt (name and id):", 'yellow'))

# Step 1: Create a function to calculate the distance between 2 people
# Formula: distance = square root of (x2-x1)² + (y2-y1)²
import math
def distance(latitude1, longitude1, latitude2, longitude2):
    return math.sqrt((latitude2 - latitude1) **2 + (longitude2 - longitude1) **2)

# Step 2: Find Bérénice Cawt in the list
berenice = None  # empty variable to store Bérénice
for person in people:  # loop through all people
    # if first name AND last name match
    if person['first_name'] == 'Bérénice' and person['last_name'] == 'Cawt':
        berenice = person  # save this person
        break  # stop the loop because we found her

# Step 3: Find the person closest to Bérénice
if berenice:  # if Bérénice was found
    closest_person = None  # to store the closest person
    min_distance = float('inf')  # minimal distance (start with infinity)
    
    # loop through all people
    for person in people:
        if person['id'] != berenice['id']:  # do not compare Bérénice with herself
            # calculate the distance between Bérénice and this person
            dist = distance(berenice['latitude'], berenice['longitude'], 
                          person['latitude'], person['longitude'])
            # if this distance is smaller than the current minimum
            if dist < min_distance:
                min_distance = dist  # update minimal distance
                closest_person = person  # save this person
    
    # Step 4: Display the result
    print(f"{closest_person['first_name']} {closest_person['last_name']} (id: {closest_person['id']})")


################################################################################

print(colored("Person living closest to Ruì Brach (name and id):", 'yellow'))

# Same logic as for Bérénice Cawt
# Step 1: Find Ruì Brach
rui = None
for person in people:
    if person['first_name'] == 'Ruì' and person['last_name'] == 'Brach':
        rui = person
        break

# Step 2: Find the closest person
if rui:
    closest_person = None
    min_distance = float('inf')  # start with infinite distance
    
    for person in people:
        if person['id'] != rui['id']:  # do not compare with himself
            # calculate the distance
            dist = distance(rui['latitude'], rui['longitude'], 
                          person['latitude'], person['longitude'])
            # if closer, update
            if dist < min_distance:
                min_distance = dist
                closest_person = person
    
    print(f"{closest_person['first_name']} {closest_person['last_name']} (id: {closest_person['id']})")

################################################################################

print(colored("10 people living closest to Josée Boshard (name and id):", 'yellow'))

# Step 1: Find Josée Boshard
josee = None
for person in people:
    if person['first_name'] == 'Josée' and person['last_name'] == 'Boshard':
        josee = person
        break

if josee:
    # Step 2: Create a list with the distance of each person relative to Josée
    distances_list = []  # empty list
    for person in people:
        if person['id'] != josee['id']:  # do not include Josée herself
            # calculate the distance between Josée and this person
            dist = distance(josee['latitude'], josee['longitude'], 
                          person['latitude'], person['longitude'])
            # add a tuple (distance, person) to the list
            distances_list.append((dist, person))
    
    # Step 3: Sort the list by distance (closest first)
    distances_list.sort(key=lambda x: x[0])  # sort by the first element (distance)
    
    # Step 4: Display the first 10 people
    for i in range(10):
        p = distances_list[i][1]  # get the person (2nd element of the tuple)
        print(f"{p['first_name']} {p['last_name']} (id: {p['id']})")

################################################################################

print(colored("Names and ids of the 23 people who work at Google:", 'yellow'))

# Step 1: Create an empty list to store Google employees
google_employees = []

# Step 2: Loop through all people
for person in people:
    # check if the person has a 'company' field
    if 'company' in person:
        # check if 'google' appears in the company name (lowercase)
        if 'google' in person['company'].lower():
            google_employees.append(person)  # add to the list

# Step 3: Display the first 23 people
for i, person in enumerate(google_employees[:23]):  # [:23] takes the first 23
    print(f"{person['first_name']} {person['last_name']} (id: {person['id']})")

print(f"Total found: {len(google_employees)}")

################################################################################

print(colored("Oldest person:", 'yellow'))

# we need datetime to handle dates
from datetime import datetime

# Step 1: Find the oldest person (= earliest birth date)
oldest = None  # to store the person
oldest_date = datetime.now()  # start with today

for person in people:
    # convert birth date from text to date
    birth_date = datetime.strptime(person['date_of_birth'], '%Y-%m-%d')
    # if this date is earlier (< means before)
    if birth_date < oldest_date:
        oldest_date = birth_date  # update earliest date
        oldest = person  # save this person

print(f"{oldest['first_name']} {oldest['last_name']} (id: {oldest['id']}) - born on {oldest['date_of_birth']}")

################################################################################

print(colored("Youngest person:", 'yellow'))

# Step 1: Find the youngest person (= most recent birth date)
youngest = None
youngest_date = datetime(1900, 1, 1)  # start with a very old date

for person in people:
    # convert birth date
    birth_date = datetime.strptime(person['date_of_birth'], '%Y-%m-%d')
    # if this date is more recent (> means after)
    if birth_date > youngest_date:
        youngest_date = birth_date
        youngest = person

print(f"{youngest['first_name']} {youngest['last_name']} (id: {youngest['id']}) - born on {youngest['date_of_birth']}")

print(colored("Average age differences:", 'yellow'))

# Step 1: Calculate the age of each person in years
ages = []  # empty list
for person in people:
    birth_date = datetime.strptime(person['date_of_birth'], '%Y-%m-%d')
    # calculate age: (today - birth) in days / 365.25
    age = (datetime.now() - birth_date).days / 365.25
    ages.append(age)

# Step 2: Sort ages from youngest to oldest
ages.sort()

# Step 3: Calculate the difference between each consecutive age
total_diff = 0
for i in range(len(ages) - 1):  # stop at the second-to-last
    diff = ages[i + 1] - ages[i]  # difference between next age and current
    total_diff += diff  # add to total

# Step 4: Calculate the average
average_diff = total_diff / (len(ages) - 1)
print(f"{average_diff:.2f} years")

################################################################################

print(colored('LEVEL 4' + ''.join(['_' for _ in range(73)]), 'green', 'on_green'))
print(colored("Most popular movie genre:", 'yellow'))

# Step 1: Count how many people like each genre
genre_count = {}  # empty dictionary: {genre: number of people}

for person in people:
    # split genres (e.g., "Drama|Romance" becomes ["Drama", "Romance"])
    genres = person['pref_movie'].split('|')
    
    # for each genre of this person
    for genre in genres:
        genre = genre.strip()  # remove extra spaces
        
        # if this genre is already in the dictionary
        if genre in genre_count:
            genre_count[genre] += 1  # add 1
        else:
            genre_count[genre] = 1  # create entry with 1

# Step 2: Find the genre with the highest count
most_popular = max(genre_count, key=genre_count.get)  # find key with max value
print(f"{most_popular} ({genre_count[most_popular]} people)")

################################################################################

print(colored("Movie genres sorted by popularity:", 'yellow'))

# Step 1: Sort genres by number of people (descending)
sorted_genres = sorted(genre_count.items(), key=lambda x: x[1], reverse=True)

# Step 2: Display each genre
for genre, count in sorted_genres:
    print(f"{genre}: {count}")

################################################################################

print(colored("List of movie genres and number of people who prefer them:", 'yellow'))

# Sort alphabetically by genre
for genre, count in sorted(genre_count.items()):
    print(f"{genre}: {count} people")

################################################################################

print(colored("Average age of men who like film noir:", 'yellow'))

# Step 1: Find all men who like Film-Noir and calculate their age
men_film_noir = []  # list to store ages

for person in people:
    # check if male AND likes Film-Noir
    if person['gender'] == 'Male' and 'Film-Noir' in person['pref_movie']:
        # calculate age
        birth_date = datetime.strptime(person['date_of_birth'], '%Y-%m-%d')
        age = (datetime.now() - birth_date).days / 365.25
        men_film_noir.append(age)

# Step 2: Calculate the average
if len(men_film_noir) > 0:
    average_age = sum(men_film_noir) / len(men_film_noir)
    print(f"{average_age:.2f} years ({len(men_film_noir)} men)")
else:
    print("No men like film noir")

################################################################################

print(colored("Average age of women who like dramas and live in the Paris timezone:", 'yellow'))

# Paris timezone is UTC+1 (longitude approximately between 0 and 15)
women_drama_paris = []  # list to store ages

for person in people:
    # Step 1: Check if female AND likes Drama
    if person['gender'] == 'Female' and 'Drama' in person['pref_movie']:
        # Step 2: Check if she lives in the Paris timezone
        # (longitude between 0 and 15 degrees)
        if 0 <= person['longitude'] <= 15:
            # Step 3: Calculate age
            birth_date = datetime.strptime(person['date_of_birth'], '%Y-%m-%d')
            age = (datetime.now() - birth_date).days / 365.25
            women_drama_paris.append(age)

# Step 4: Calculate and display the average
if len(women_drama_paris) > 0:
    average_age = sum(women_drama_paris) / len(women_drama_paris)
    print(f"{average_age:.2f} years ({len(women_drama_paris)} women)")
else:
    print("No matching women")

################################################################################

print(colored("""Man seeking a man who lives closest to another man with at least one movie preference in common (display both and the distance between them):""", 'yellow'))

# Step 1: Create a list of men seeking men
men_seeking_men = []
for p in people:
    if p['gender'] == 'Male' and p['looking_for'] == 'M':
        men_seeking_men.append(p)

# Step 2: Create a list of all men
men_available = []
for p in people:
    if p['gender'] == 'Male':
        men_available.append(p)

# Step 3: Find the closest pair with at least one genre in common
min_distance_found = float('inf')  # minimal distance starts at infinity
best_match = None  # to store the best pair

# for each man seeking a man
for seeker in men_seeking_men:
    # convert his genres to a set (e.g., {"Drama", "Romance"})
    seeker_genres = set(seeker['pref_movie'].split('|'))
    
    # for each available man
    for available in men_available:
        if available['id'] != seeker['id']:  # not with himself
            # convert genres to a set
            available_genres = set(available['pref_movie'].split('|'))
            # find common genres (intersection)
            common_genres = seeker_genres & available_genres
            
            # if they have at least one genre in common
            if len(common_genres) > 0:
                # calculate distance
                dist = distance(seeker['latitude'], seeker['longitude'],
                              available['latitude'], available['longitude'])
                
                # if this is the smallest distance found
                if dist < min_distance_found:
                    min_distance_found = dist
                    best_match = (seeker, available, common_genres)

# Step 4: Display the result
if best_match:
    seeker, available, common = best_match
    print(f"{seeker['first_name']} {seeker['last_name']} (id: {seeker['id']})")
    print(f"  ↔ {available['first_name']} {available['last_name']} (id: {available['id']})")
    print(f"Distance: {min_distance_found:.2f}")
    print(f"Common genres: {', '.join(common)}")

################################################################################

print(colored("List of female/male couples who have the same movie preferences:", 'yellow'))

# Step 1: Create two separate lists
women = []  # all women
for p in people:
    if p['gender'] == 'Female':
        women.append(p)

men = []  # all men
for p in people:
    if p['gender'] == 'Male':
        men.append(p)

# Step 2: Find all female/male pairs with EXACTLY the same preferences
matching_couples = []  # empty list to store couples

for woman in women:  # for each woman
    for man in men:  # for each man
        # if their movie preferences are EXACTLY the same
        if woman['pref_movie'] == man['pref_movie']:
            matching_couples.append((woman, man))  # add the couple

# Step 3: Display results
print(f"Number of possible couples: {len(matching_couples)}")

# display the first 10 couples
for i, (woman, man) in enumerate(matching_couples[:10]):
    print(f"{woman['first_name']} {woman['last_name']} (id: {woman['id']}) ♥ {man['first_name']} {man['last_name']} (id: {man['id']}) - {woman['pref_movie']}")

if len(matching_couples) > 10:
    print(f"... and {len(matching_couples) - 10} more couples")

################################################################################

print(colored('MATCH' + ''.join(['_' for _ in range(73)]), 'green', 'on_green'))
"""
    MATCHING RULES:
    - Match people with the gender they are looking for (man or woman)
    - Prioritize those with the most shared tastes
    - Then those who are geographically closest
    - People who work at Google can only be matched with other Google employees
    - Someone who does not like Drama cannot be matched with someone who does
    - Someone who likes Adventure must be matched with someone who also likes Adventure
    - Age difference must be < 25% of the older person's age
"""
print(colored("List of couples to match (name and id for each member):", 'yellow'))
print(colored('Example:', 'green'))
print(colored('1 Alice A.\t2 Bob B.'))

import time
start_time = time.time()  # start the timer

# ===== HELPER FUNCTIONS =====

# Function 1: Calculate a person's age
def get_age(birth_date_str):
    birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d')
    age = (datetime.now() - birth_date).days / 365.25
    return age

# Function 2: Check if the person works at Google
def works_at_google(person):
    if 'company' in person:
        return 'google' in person['company'].lower()
    return False

# Function 3: Calculate compatibility score between 2 people
def compatibility_score(p1, p2):
    # Convert genres to sets for easier comparison
    genres1 = set(p1['pref_movie'].split('|'))
    genres2 = set(p2['pref_movie'].split('|'))
    
    # RULE 1: Drama - either both like it or neither likes it
    if ('Drama' in genres1) != ('Drama' in genres2):
        return None  # incompatible
    
    # RULE 2: Adventure - if one likes it, the other must like it too
    if ('Adventure' in genres1) and ('Adventure' not in genres2):
        return None
    if ('Adventure' in genres2) and ('Adventure' not in genres1):
        return None
    
    # RULE 3: Google - either both work at Google or neither does
    if works_at_google(p1) != works_at_google(p2):
        return None
    
    # RULE 4: Age - difference < 25% of the older person's age
    age1 = get_age(p1['date_of_birth'])
    age2 = get_age(p2['date_of_birth'])
    max_age = max(age1, age2)
    age_diff = abs(age1 - age2)
    if age_diff > max_age * 0.25:
        return None
    
    # SCORE CALCULATION: more genres in common = better score
    common_genres = len(genres1 & genres2)  #