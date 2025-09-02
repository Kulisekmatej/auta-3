def get_array_size(prompt):  # Funkce pro načtení kladné velikosti pole
    while True:
        try:
            size = int(input(prompt))            # Převedení vstupu na celé číslo
            if size > 0:
                return size                     # Vrácení velikosti, pokud je platná
            print("Prosím zadejte kladné číslo.")  # Chybová hláška pro nekladné číslo
        except ValueError:
            print("Prosím zadejte platné číslo.")  # Chybová hláška pro nečíselný vstup


def get_array_values(size, prompt, fixed_params=None):  # Funkce pro získání hodnot do seznamu
    values = []
    if fixed_params:
        values.extend(fixed_params)             # Přidání pevně daných parametrů
        for i in range(len(fixed_params), size):
            value = input(f"{prompt} #{i + 1}: ")  # Dotaz na zbývající položky
            values.append(value)               # Uložení hodnoty
    else:
        for i in range(size):
            value = input(f"{prompt} #{i + 1}: ")  # Dotaz na všechny položky
            values.append(value)
    return values                              # Vrácení seznamu hodnot


# 1. & 2. Vytvoření a načtení seznamu názvů aut
num_cars = get_array_size("Zadejte počet aut: ")  # Počet aut
cars = get_array_values(num_cars, "Zadejte název auta")  # Seznam názvů aut

# 3. Výpis názvů aut
print("\nZadaná auta:", ", ".join(cars))      # Výpis aut oddělených čárkami

# 4. & 5. Vytvoření a načtení seznamu parametrů
num_params = get_array_size("Zadejte počet parametrů: ")  # Počet parametrů
fixed_params = ["Cena", "Procento poklesu"]  # Pevné první dva parametry
parameters = get_array_values(num_params, "Zadejte název parametru", fixed_params)  # Seznam parametrů

# 6. Výpis parametrů do sloupce
print("\nZadané parametry:")
for param in parameters:
    print(param)                               # Jeden parametr na řádek

# 7. Vytvoření a naplnění dvourozměrného pole hodnot
values = []
for i in range(num_params):                     # Pro každý parametr
    row = []
    for j in range(num_cars):                  # Pro každé auto
        while True:
            try:
                value = int(input(f"Zadejte hodnotu pro {parameters[i]} - {cars[j]}: "))  # Číselná hodnota
                row.append(value)              # Přidání do řádku
                break
            except ValueError:
                print("Prosím zadejte platné číslo.")  # Opakování při chybě
    values.append(row)                          # Přidání řádku do matice

# Získání počtu let pro výpočet
num_years = get_array_size("Zadejte počet let pro výpočet: ")  # Počet let

# 8. Výpis původní tabulky hodnot
print("\nVýpis zadaných hodnot")
print(" " * 20, end="")                   # Odsazení pro záhlaví
for car in cars:
    print(f"{car:8}", end="")              # Sloupcová šířka 8
print("\n" + " " * 20 + "-" * (8 * len(cars)))  # Oddělovač
for i in range(num_params):                    # Pro každý parametr
    print(f"Parametr č. {i} {parameters[i]}: ", end="")  # Číslo + název parametru
    for value in values[i]:                   # Hodnoty pro toto auto
        print(f"{value:8}", end="")
    print()

# 9. Výpis vývoje ceny aut v čase
print("\nVývoj ceny vozů v letech:")
print(" " * 8, end="")                    # Odsazení pro rok
for car in cars:
    print(f"{car:12}", end="")             # Sloupcová šířka 12
print()
print("-" * (8 + 12 * len(cars)))           # Oddělovač

current_year = 2025                            # Počáteční rok
for year in range(num_years):
    print(f"{current_year + year:<8}", end="")  # Tisk roku
    for j in range(num_cars):                  # Pro každé auto
        current_price = values[0][j] * ((100 - values[1][j]) / 100) ** year  # Výpočet ceny
        print(f"{int(current_price):12}", end="")  # Zaokrouhlení
    print()

# 10. Výpis meziročního poklesu hodnoty
print("\nMeziroční pokles hodnoty vozů:")
print(" " * 8, end="")                    # Odsazení pro rok
for car in cars:
    print(f"{car:12}", end="")
print()
print("-" * (8 + 12 * len(cars)))           # Oddělovač
for year in range(num_years):                  # Pro každý rok
    print(f"{current_year + year:<8}", end="")  # Tisk roku
    for j in range(num_cars):                  # Pro každé auto
        price_current = values[0][j] * ((100 - values[1][j]) / 100) ** year  # Cena teď
        price_next = values[0][j] * ((100 - values[1][j]) / 100) ** (year + 1)  # Cena příští rok
        price_decrease = price_current - price_next  # Rozdíl = pokles
        print(f"{int(price_decrease):12}", end="")  # Zaokrouhlení
    print()