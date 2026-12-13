# Einfluss der Futterart auf das Gewicht von Hühnern

Explorative Datenanalyse und Statistik mit Python. Projekt aus Modul 2 (*EDA, Statistik und Git*) meiner Weiterbildung **KI & Data Science** am Data Science Institute.

## Fragestellung
Hat die Futterart einen Einfluss auf die Gewichtsentwicklung von Hühnern, und ab welchem Alter wird der Unterschied sichtbar?

## Daten
Fütterungsversuch mit 50 Hühnern und vier Futterarten. Gemessen wurde das Gewicht (g) zu mehreren Zeitpunkten (Alter in Tagen). Die Datei `huhn.xlsx` wurde im Kurs bereitgestellt und ist hier nicht enthalten.

## Vorgehen
1. Daten laden und Struktur prüfen
2. Fehlende Werte behandeln (eine leere Zeile und ein Huhn ohne Altersangaben entfernt, Datentypen angepasst)
3. Verteilungen von Gewicht, Alter und Futterarten
4. Gewichtsverlauf je Futterart und je Huhn (Linien- und facettierte Diagramme)
5. Spearman-Korrelation zwischen Alter und Gewicht
6. Altersklassen (Jung, Mittel, Alt) und Boxplots je Futterart
7. Einfaktorielle ANOVA für die älteren Hühner

## Ergebnisse
- Alter und Gewicht hängen stark zusammen: **Spearman ρ = 0,904** (p < 0,001).
- Bei Hühnern ab 15 Tagen unterscheidet sich das Gewicht je Futterart deutlich: **ANOVA F = 16,21** (p < 0,001).
- **Futterart 3** führt im Alter zum höchsten Gewicht, **Futterart 4** zur gleichmäßigsten Entwicklung, **Futterart 1** zur geringsten Zunahme.
- Im jungen Alter spielt die Futterart kaum eine Rolle, die Unterschiede wachsen mit dem Alter.

Details, Diagramme und Grenzen der Analyse stehen im Notebook [`EDA_Futterart_Huehner.ipynb`](EDA_Futterart_Huehner.ipynb).

## Interaktive Streamlit-App
In [`app.py`](app.py) lassen sich die Daten interaktiv erkunden: Futterart auswählen, Gewichtsverteilung und Gewichtsverlauf der Hühner dieser Futterart ansehen, dazu der Boxplot nach Altersklasse und Futterart.

## Tools
Python · Pandas · Seaborn · Matplotlib · SciPy · Jupyter · Streamlit

## Ausführen
```bash
pip install -r requirements.txt
jupyter notebook EDA_Futterart_Huehner.ipynb   # Analyse
streamlit run app.py                            # interaktive App
```
Die Datei `huhn.xlsx` muss im selben Ordner liegen.
