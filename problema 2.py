
import pandas as pd
import matplotlib.pyplot as plt

# Citim datele din fisierul CSV
df = pd.read_csv("data.csv")

# Verificam daca exista coloanele necesare
coloane = ["Durata", "Puls", "MaxPuls", "Calorii"]

for coloana in coloane:
    if coloana not in df.columns:
        raise ValueError("Lipseste coloana: " + coloana)

# Valorile personale
X = 13
Y = 7

# X % 6 = 1
# Stil: triunghiuri albastre si galbene


# GRAFICUL 1: Toate valorile din cele 4 coloane

plt.figure(figsize=(10, 6))

for coloana in coloane:
    plt.plot(
        df[coloana],
        marker="^",
        label=coloana
    )

plt.title("Reprezentarea tuturor datelor")
plt.xlabel("Numarul inregistrarii")
plt.ylabel("Valoare")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("grafic1.png")
plt.show()


# GRAFICUL 2: Primele X = 13 valori
# pentru Durata, Puls si Calorii

plt.figure(figsize=(10, 6))

for coloana in ["Durata", "Puls", "Calorii"]:
    plt.plot(
        df[coloana].head(X).reset_index(drop=True),
        color="blue",
        marker="^",
        label=coloana
    )

plt.title("Primele 13 valori")
plt.xlabel("Numarul valorii")
plt.ylabel("Valoare")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("grafic2.png")
plt.show()


# GRAFICUL 3: Ultimele Y = 7 valori
# pentru Durata si Puls

plt.figure(figsize=(10, 6))

for coloana in ["Durata", "Puls"]:
    plt.plot(
        df[coloana].tail(Y).reset_index(drop=True),
        color="yellow",
        marker="^",
        label=coloana
    )

plt.title("Ultimele 7 valori")
plt.xlabel("Numarul valorii")
plt.ylabel("Valoare")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("grafic3.png")
plt.show()

print("Graficele au fost generate cu succes!")
