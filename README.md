# Einfluss der Futterart auf das Gewicht von Hühnern

Explorative Datenanalyse und Statistik mit Python: Wachsen Hühner je nach Futter unterschiedlich schnell?

**Ergebnis:** Hühner mit Futterart 3 wiegen nach 21 Tagen im Schnitt **89 g mehr** als Hühner mit Futterart 1 (Tukey-Test, p = 0,008). Zwischen den anderen Futterarten ist kein Unterschied sicher belegt.

![Gewichtsverlauf und Endgewicht je Futterart](bilder/ergebnis.png)

## Vorgehen

1. Daten laden und Struktur prüfen
2. Fehlende Werte behandeln (eine leere Zeile und 11 Messungen ohne Altersangabe entfernt)
3. Verteilungen und Gewichtsverlauf je Futterart und je Huhn darstellen
4. Zusammenhang zwischen Alter und Gewicht (Spearman ρ = 0,904)
5. Endgewicht vergleichen: Voraussetzungen prüfen, dann ANOVA und Tukey-Test

**Wichtig für die Statistik:** Jedes Huhn wurde bis zu 12-mal gewogen. Die Messungen sind also nicht unabhängig. Deshalb vergleicht die ANOVA nur den letzten Messtag, mit genau einem Wert pro Huhn.

| Test (Tag 21, 44 Hühner) | Ergebnis |
| --- | --- |
| Shapiro-Wilk / Levene | p = 0,906 / p = 0,329, Voraussetzungen nicht verletzt |
| ANOVA | F = 4,13, p = 0,012, Eta² = 0,24 |
| Tukey | nur Futterart 3 gegen 1 signifikant (p = 0,008) |

Alle Schritte, Diagramme und Grenzen: [`EDA_Futterart_Huehner.ipynb`](EDA_Futterart_Huehner.ipynb)

## Grenzen

- Kleine Gruppen: 9 bis 15 Hühner je Futterart am letzten Messtag
- Nicht alle Hühner wurden bis Tag 21 gemessen
- Ein gemischtes Modell könnte den ganzen Verlauf auswerten, nicht nur den letzten Tag

## Ausführen

```bash
pip install -r requirements.txt
jupyter notebook EDA_Futterart_Huehner.ipynb   # Analyse
streamlit run app.py                            # interaktive App
```

In der App lassen sich Gewichtsverteilung und Gewichtsverlauf je Futterart ansehen.

## Daten

R-Datensatz [ChickWeight](https://search.r-project.org/R/refmans/datasets/html/ChickWeight.html) (Crowder und Hand, 1990): 50 Hühner, vier Futterarten, 578 Zeilen. `data/huhn.csv` hat deutsche Spaltennamen, neu nummerierte Hühner und einige nachträglich eingebaute Lücken, wie in der Übungsdatei aus dem Kurs.

## Tools

Python · Pandas · Seaborn · Matplotlib · SciPy · Jupyter · Streamlit

Projekt aus meiner Weiterbildung am Data Science Institute, im Dezember 2026 überarbeitet.
