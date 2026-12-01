# Uzdevums (procentu darbs):
# Izveidojat divus mainīgos - svars un distance
svars = 10
distance = 10.0
# Uzrakstāt divas funkcijas kas pielieto šos mainīgos - 
# aprēķināt piegādi un izvadīt piegādes tipu
# Aprēķināt piegādi izvada piegādes cenu, kas tiek aprēķināti šādi - 
# Svars līdz 2kg - EUR3
# Svars no 2 līdz 5kg - EUR5
# Svars > 5kg - EUR8
# Tad pievieno EUR0.10 par katru kilometru
def aprēķināt_piegādi(svars, distance):
    rezultāts = 0
    if svars > 0 and svars <= 2:
        rezultāts = 2
    elif svars > 2 and svars <= 5:
        rezultāts = 5
    else:
        rezultāts = 8
    return rezultāts + (distance * 0.10)
# Piegādes tips izvada 
# 'Vietējā' ja distance < 10km
# 'Reģionālā' ja distance ir 10-50km
# 'Gara distance' ja distance >50km
def piegādes_tips(distance):
    if distance < 10:
        print('vietējā')
    elif distance >= 10 and distance < 50:
        print('reģionālā')
    else:
        print('gara distance')

# Izsaucat šīs funkcijas ar testa datiem.
aprēķināt_piegādi(svars, distance)
piegādes_tips(distance)

# Uzdevums: Izveidot programmu, kurā lietotājs ievada vārdnīcā sekojošos
# datus: Cilvēka vārds, uzvārds, vecums un dzīvesvieta.
vārds = input("vārds")
vārdnīca = {}
vārdnīca['vārds'] = vārds
vārdnīca['uzvārds'] = input("uzvārds")
vārdnīca['vecums'] = int(input("vecums"))
vārdnīca['dzīvesvieta'] = input('dzīvesvieta')
print(vārdnīca)

# Uzdevums: Dota vārdnīca dict1
dict1 = {
  1: 100,
  2: 600,
  3: 200,
  4: 800,
  5: 499
}
# Izvadāt atslēgas, kurām vērtība > 500
for atslēga, vērtība in dict1.items():
    if vērtība > 500:
        print(atslēga)

# Uzdevums: Atrodat dārgāko produktu 
# vārdnīcā
cenas = {
    "Ābols": 0.70,
    "Maize": 1.50,
    "Kafija": 4.50,
    "Piens": 1.20,
    "Siers": 3.40,
}
lielākā_atsl = ""
lielākā_vērt = 0
for atslēga, vērtība in cenas.items():
    if vērtība > lielākā_vērt:
        lielākā_vērt = vērtība
        lielākā_atsl = atslēga
print(lielākā_atsl)

# Uzdevums: Apvienojat divas vārdnīcas
cilvēka_informācija = {
    "Vārds": "Jānis",
    "Vecums": 18
}
cilvēka_atzīmes = {
    "matemātika": 8,
    "fizika": 7,
    "programmēšana": 9
}
# 1. variants
for atslēga, vērtība in cilvēka_atzīmes.items():
    cilvēka_informācija[atslēga] = vērtība
# 2. variants - ievieto visas vērtības
# no otrās vārdnīcas (cilvēka_atzīmes)
# pirmajā vārdnīcā.
cilvēka_informācija.update(cilvēka_atzīmes)

# Uzdevums - izdzēst lietotāja ievadītu atslēgu no vārdnīcas cilvēka_informācija
print(cilvēka_informācija)
ievade = input("Dzēšamā atslēga")
if ievade in cilvēka_informācija: # Pārbaudam vai eksistē šāda atslēga vārdnīcā
    cilvēka_informācija.pop(ievade)
    # del cilvēka_informācija[ievade]
else:
    print("Atslēga neeksistē")
print(cilvēka_informācija)

# Uzdevums: Izvadāt informāciju par produktiem 
# piem. "Ābols maksā 0.70, pieejami 20 gab".
produkti = [
    {"nosaukums": "Ābols", "cena": 0.70, "daudzums": 20},
    {"nosaukums": "Piens", "cena": 1.30, "daudzums": 8},
    {"nosaukums": "Maize", "cena": 1.50, "daudzums": 12},
    {"nosaukums": "Siers", "cena": 3.50, "daudzums": 5}
]
for produkts in produkti:
    print(f"{produkts['nosaukums']} maksā {produkts['cena']}, pieejami {produkts['daudzums']} gab")
# Uzdevums: Izdzēšat vārdnīcas no saraksta produkti, kurām
# daudzums > 10.
for produkts in produkti:
    if produkts["daudzums"] > 10:
        produkti.remove(produkts)
print(produkti)