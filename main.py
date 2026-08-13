# 1.EDA

import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("data/peng.csv")

# 1. EDA

#ver as primeiras 5 linhas 
print(df.head(5))

#quantidade de linhas e colunas
print(df.shape)

#resumo das colunas
print(df.info())

# 2. Limpeza 

#remove 11 nulos que havia
df= df.dropna(subset=["sex"])

#remove linhas que estão totalmente nulas
df = df.dropna(how="all")

#remove colunas que estão totalmente nulas
df = df.dropna(axis=1, how="all")

print(df.info())

#substitui nomes
df["sex"] = df["sex"].replace({"Male": "M", "Female": "F"})
print(df["sex"].unique())

# 3. Mão na massa
media_peso = df.groupby(["species", "sex"])["body_mass_g"].mean() 
print(media_peso)

media_nadadeira = df.groupby(["species", "sex"])["flipper_length_mm"].mean()
print(media_nadadeira)

#histograma-geral

plt.figure(figsize =(6,4))
plt.hist(df["bill_length_mm"], color="mediumpurple", edgecolor="black")
plt.title("Distribuição do comprimento do bico dos pinguins")
plt.xlabel("Comprimento do bico (mm)")
plt.ylabel("numero de pinguins")
plt.show()

#histograma-espécie

plt.figure(figsize=(6,4))
plt.hist(df["species"], bins= 3, color="mediumpurple", edgecolor="black")
plt.title("Distribuição de espécies dos pinguins")
plt.xlabel("espécies")
plt.ylabel("numero de pinguins")
plt.show()

#histograma-sexo
plt.figure(figsize=(6,4))
plt.hist(df["sex"], bins=2, color="mediumpurple", edgecolor="black")
plt.title("Distribuição sexo dos pinguins")
plt.xlabel("sexo")
plt.ylabel("numero de pinguins")
plt.show()