from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = Path(__file__).with_name("data.csv")
REQUIRED_COLUMNS = ["Durata", "Puls", "MaxPuls", "Calorii"]

# Pentru Marin Andrei:
X = 6
Y = 5

df = pd.read_csv(CSV_FILE)

missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
if missing:
    raise ValueError(f"Lipsesc coloanele obligatorii din CSV: {missing}")

# 1. Toate valorile pentru toate coloanele.
plt.figure(figsize=(10, 5))
for column in REQUIRED_COLUMNS:
    plt.plot(df.index, df[column], marker="o", label=column)
plt.title("Toate valorile din fisierul CSV")
plt.xlabel("Indexul inregistrarii")
plt.ylabel("Valoare")
plt.grid(True)
plt.legend()
plt.tight_layout()

# 2. Primele X valori pentru Durata, Puls si Calorii.
first_x = df[["Durata", "Puls", "Calorii"]].head(X)
plt.figure(figsize=(10, 5))
for column in ["Durata", "Puls", "Calorii"]:
    plt.plot(first_x.index, first_x[column], marker="o", label=column)
plt.title(f"Primele {X} valori: Durata, Puls si Calorii")
plt.xlabel("Indexul inregistrarii")
plt.ylabel("Valoare")
plt.grid(True)
plt.legend()
plt.tight_layout()

# 3. Ultimele Y valori pentru Durata si Puls.
# X % 6 == 0 => culori negru/rosu si marker cerc.
last_y = df[["Durata", "Puls"]].tail(Y)
plt.figure(figsize=(10, 5))
plt.plot(last_y.index, last_y["Durata"], color="black", marker="o",
         label="Durata")
plt.plot(last_y.index, last_y["Puls"], color="red", marker="o",
         label="Puls")
plt.title(f"Ultimele {Y} valori: Durata si Puls")
plt.xlabel("Indexul inregistrarii")
plt.ylabel("Valoare")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()
