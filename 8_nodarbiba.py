# Uzdevums - Izveidojat funkciju, kas pārbauda vai dotā parole atbilst nosacījumiem
# Parolei jābūt vismaz 5 simboliem un jāsatur skaitli un vienu 
# no sekojošajiem simboliem - !@#$%^&*(). 
# Funkcija atgriež True ja atbilst nosacījumiem, False ja neatbilst.
# Pārbaudat vismaz 3 paroles.`
def pārbaudīt_paroli(parole):
    if len(parole) < 5:
        return False
    atrasts_skaitlis = False
    atrasts_simbols = False
    simboli = "!@#$%^&*()"
    for simbols in parole:
        if simbols.isdigit():
            atrasts_skaitlis = True
        if simbols in simboli:
            atrasts_simbols = True
    if atrasts_simbols and atrasts_skaitlis:
        return True
    else:
        return False
print(pārbaudīt_paroli("Lavizes2A"))
print(pārbaudīt_paroli("Lavizes2A!"))
print(pārbaudīt_paroli("parole!"))

# Uzdevums (procentu darbs):
# Izveidojat divus mainīgos - svars un distance
# Uzrakstāt  divas funkcijas kas pielieto šos mainīgos - 
# aprēķināt piegādi un izvadīt piegādes tipu
# Aprēķināt piegādi izvada piegādes cenu, kas tiek aprēķināti šādi - 
# Svars līdz 2kg - EUR3
# Svars no 2 līdz 5kg - EUR5
# Svars > 5kg - EUR8
# Tad pievieno EUR0.10 par katru kilometru
# Piegādes tips izvada 
# 'Vietējā' ja distance < 10km
# 'Reģionālā' ja distance ir 10-50km
# 'Gara distance' ja distance >50km
# Izsaucat šīs funkcijas ar testa datiem.

# Vārdnīcas
#saraksts = [ "123", "asda" ]
#saraksts[0]
mainīgais = "vērtība"
vārdnīca = {
    "atslēga": "vērtība",
    0: "viens",
    1: "divi",
    mainīgais: "kaut kas" # "vērtība": "kaut kas"
}
print(vārdnīca["atslēga"])
print(vārdnīca[0])
print(vārdnīca[mainīgais])

lietotājs1 = {
    "lietotājvārds": "Jānis",
    "parole": "12345"
}
lietotājs2 = {
    "lietotājvārds": "Pēteris",
    "parole": "6545321"
}
datubāze = [lietotājs1, lietotājs2]

# Vārdnīcas ir datu tips, kas glabā vērtības formātā
# Atslēga <-> vērtība, t.i. atslēga tiek lietota lai
# piekļūtu kādai noteiktai vērtībai.

# Noderīgas funkcijas
lietotājs1 = {
    "lietotājvārds": "Jānis",
    "parole": "12345"
}
# Iegūt individuālus atslēga <-> vērtība pārus
for key, value in lietotājs1.items():
    print(f"Atslēga: {key}, Vērtība: {value}")
# Iegūt tikai atslēgas
for key in lietotājs1.keys():
    print(f"Atslēga: {key}")
# Iegūt tikai vērtības
for value in lietotājs1.values():
    print(f"Vērtība: {value}")

# Praktisks piemērs:
# Dota vārdnīca ar vērtībām, izvadīt visas vērtības * 2
vardn = {
  0: 10,
  2: 34,
  3: 56,
  "teksts": 67
}
for value in vardn.values():
    print(value*2)

# Vērtību pievienošana (vai atjaunošana)
# 1. variants - vērtību piešķiršana
lietotājs1["jauna_atslēga"] = "jauna vērtība"
# 2. variants - update funkcija - eksistējošās vērtības tiks pārrakstītas
lietotājs1.update({"jauna_atslēga_2": "jauna vērtība 2"})
print(lietotājs1)

# Uzdevums: Izveidot programmu, kas izveido vārdnīcu kurā atslēgas
# ir skaitļi no 1 līdz 10, un vērtības ir šie skaitļi kvadrātā
tukša_vārdnīca = {}
for iii in range(1, 11):
    #tukša_vārdnīca[iii] = iii*iii
    tukša_vārdnīca.update({iii: iii*iii})
print(tukša_vārdnīca)

# Vērtību izņemšana no vārdnīcas
# 1. Variants
tukša_vārdnīca["atslēga"] = 0
tukša_vārdnīca.pop("atslēga") # dzēš
# 2. Variants
tukša_vārdnīca["atslēga"] = 0
del tukša_vārdnīca["atslēga"] # dzēš

# Uzdevums: (Dots) Tiek ģenerēts saraksts ar 20 vērtībām
# Ar ciklu izdzēst katru otro vērtību (atslēgas ir ar nepāra skaitļiem)
# Vārdnīcas garums - cik ieraksti (atslēgu-vērt pāri) ir vārdnīcā: len(vardnica)
import random
vardnica = {}
for iii in range(0, 20):
    vardnica[iii] = random.randint(1, 1000)
print(vardnica)

# Izmanto faktu, ka atslēgas visas ir skaitļi
for iii in range(0, len(vardnica.keys()), 2):
    del vardnica[iii]
print(vardnica)
# Uzdevums padomāt: 
#   Kā iet pāri katrai otrajai vērtībai ja atslēgas ir piem. teksts?