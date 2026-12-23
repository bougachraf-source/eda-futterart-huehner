import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Titel der App
st.title("Einfluss der Futterart auf das Gewicht von Hühnern")

# Datensatz laden
df = pd.read_csv("data/huhn.csv")

# Fehlende Werte entfernen
df = df.dropna().astype(int)

# Vorschau der Daten anzeigen
st.header("Datenvorschau")
st.dataframe(df.head())

# Futterart auswählen
futterart = st.selectbox(
    "Wähle eine Futterart:",
    sorted(df["futter"].unique())
)

# Daten nach Futterart filtern
df_filter = df[df["futter"] == futterart]

# Histogramm der Gewichte
fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(
    data=df_filter,
    x="gewicht",
    bins=15,
    ax=ax
)

ax.set_xlabel("Gewicht (g)")
ax.set_ylabel("Häufigkeit")
ax.set_title(f"Gewichtsverteilung für Futterart {futterart}")

# Histogramm anzeigen
st.pyplot(fig)

# Gewichtsentwicklung über das Alter
fig, ax = plt.subplots(figsize=(8, 4))
sns.lineplot(
    data=df_filter,
    x="alter",
    y="gewicht",
    marker="o",
    hue="huhn",
    legend=False,
    ax=ax
)

ax.set_xlabel("Alter (Tage)")
ax.set_ylabel("Gewicht (g)")
ax.set_title(f"Zusammenhang zwischen Alter und Gewicht für Futterart {futterart}")

# Liniendiagramm anzeigen
st.pyplot(fig)

# Altersklassen bilden
df['Altersklasse'] = pd.cut(
    df['alter'],
    bins=[-1, 7, 14, df['alter'].max()],
    labels=['Jung', 'Mittel', 'Alt']
)

# Boxplot nach Altersklasse und Futterart
fig, ax = plt.subplots(figsize=(8, 4))
sns.boxplot(
    x="Altersklasse",
    y="gewicht",
    hue="futter",
    data=df,
    ax=ax
)

# Achsen und Titel beschriften
ax.set_xlabel("Altersklasse")
ax.set_ylabel("Gewicht (g)")
ax.set_title("Gewichtsverteilung der Hühner nach Altersklasse und Futterart")

# Legende und Gitter hinzufügen
ax.legend(title="Futterart")
ax.grid(axis='y', linestyle='--', alpha=0.7)

# Boxplot anzeigen
st.pyplot(fig)


st.write("Der größte Gewichtsunterschied ist innerhalb der Gruppe der alten Hühner erkennbar, wobei Futterart 3 im Durchschnitt das größte Gewicht erzielt.")
st.write("Am letzten Messtag (Tag 21) ist nur der Unterschied zwischen Futterart 3 und Futterart 1 statistisch gesichert (Tukey-Test, p = 0,008).")
st.caption("Daten: R-Datensatz ChickWeight (Crowder und Hand, 1990), mit eingebauten Lücken für die Datenbereinigung.")
