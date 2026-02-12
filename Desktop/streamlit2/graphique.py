import streamlit as st
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

st.title("Manipulation de données et création de graphiques")

# Choix du dataset
dataset_name = st.selectbox(
    "Quel dataset veux-tu utiliser ?",
    ["flights", "iris", "tips"]
)

# Chargement du dataset
df = sns.load_dataset(dataset_name)

# Affichage du dataframe
st.dataframe(df)

# Sélection des colonnes
col_x = st.selectbox("Choisissez la colonne X", df.columns)
col_y = st.selectbox("Choisissez la colonne Y", df.columns)

# Choix du graphique
graph_type = st.selectbox(
    "Quel graphique veux-tu utiliser ?",
    ["scatter_chart", "line_chart", "bar_chart"]
)

# Création du graphique
if graph_type == "scatter_chart":
    st.scatter_chart(df[[col_x, col_y]])

elif graph_type == "line_chart":
    st.line_chart(df[[col_x, col_y]])

elif graph_type == "bar_chart":
    st.bar_chart(df[[col_x, col_y]])

# Checkbox pour matrice de corrélation
if st.checkbox("Afficher la matrice de corrélation"):

    st.subheader("Matrice de corrélation")

    # Sélection des colonnes numériques uniquement
    numeric_df = df.select_dtypes(include="number")

    corr = numeric_df.corr()

    fig, ax = plt.subplots()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)

    st.pyplot(fig)
