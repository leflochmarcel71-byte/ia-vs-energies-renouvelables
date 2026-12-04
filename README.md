# IA vs énergies renouvelables : benchmark boursier sur 5 ans

Deux thèmes d'investissement « d'avenir » s'affrontent depuis la fin 2021 : **l'intelligence artificielle** et **la transition énergétique**. Ce projet compare leur performance, leur risque et leur corrélation, avec le S&P 500 comme référence.

![Graphique](chart.png)

## Univers comparé

| Ticker | Quoi | Thème |
|---|---|---|
| AIQ | Global X Artificial Intelligence & Technology ETF | IA (panier) |
| NVDA | NVIDIA | IA (titre phare) |
| ICLN | iShares Global Clean Energy ETF | Renouvelables (panier) |
| FSLR | First Solar | Renouvelables (solaire) |
| NEE | NextEra Energy | Renouvelables (producteur d'électricité) |
| SPY | SPDR S&P 500 ETF | Marché américain |

Période : clôtures mensuelles de **décembre 2021 à décembre 2026** (61 mois).

## Résultats

| Ticker | Groupe | Perf. totale | Perf. annualisée | Volatilité ann. | Rendement/risque | Pire baisse |
|:--|:--|:--|:--|:--|--:|:--|
| NVDA | IA | +412.0% | +38.6% | 50.2% | 0.77 | -58.7% |
| AIQ | IA | +82.1% | +12.7% | 25.6% | 0.50 | -39.7% |
| FSLR | Renouvelables | +75.8% | +11.9% | 57.7% | 0.21 | -53.7% |
| SPY | Marché | +55.6% | +9.2% | 15.6% | 0.59 | -24.8% |
| NEE | Renouvelables | -6.3% | -1.3% | 25.6% | -0.05 | -40.9% |
| ICLN | Renouvelables | -27.2% | -6.1% | 27.9% | -0.22 | -50.2% |

## Ce que j'en retiens

1. **L'IA a gagné nettement sur la période.** Le panier IA (AIQ) bat le S&P 500 d'environ 3,5 points par an. Le panier renouvelables (ICLN) perd de l'argent sur 5 ans.
2. **Mais le résultat de l'IA dépend d'un seul titre.** NVIDIA fait ×5, mais avec une baisse maximale de près de 60 % : il fallait tenir. AIQ, plus diversifié, rapporte beaucoup moins mais limite la pire baisse à 40 %.
3. **« Renouvelables » ne veut pas dire un seul secteur.** First Solar a fortement progressé alors que l'ETF ICLN a reculé : la sélection de titres compte plus que le thème.
4. **Le S&P 500 reste difficile à battre en ajusté du risque.** Seul NVDA fait mieux que lui en rendement par unité de volatilité.
5. **Corrélation :** l'IA suit de près le marché (AIQ/SPY = 0,85). NextEra, un producteur d'électricité régulé, est presque décorrélé de l'IA (0,14) et apporte donc de la diversification.

## Lancer l'analyse

```bash
pip install -r requirements.txt
python benchmark.py        # affiche le tableau et la corrélation, régénère chart.png
python benchmark.py --md   # même tableau au format Markdown
```

## Méthode et limites

- **Données :** clôtures mensuelles issues d'Interactive Brokers, dans `data/prices_monthly.csv`. Le dernier point correspond au début de décembre 2026.
- **Les prix ne sont pas ajustés des dividendes.** Cela pénalise surtout NEE et SPY, qui versent un dividende.
- Le ratio « rendement/risque » vaut perf. annualisée / volatilité, sans taux sans risque : ce n'est pas un vrai ratio de Sharpe.
- 5 ans, c'est une seule période, très marquée par la hausse des taux de 2022 et le boom de l'IA générative. **Ce n'est pas un conseil d'investissement.**

## Pistes d'amélioration

- Intégrer les dividendes (rendement total)
- Ajouter un vrai ratio de Sharpe avec le taux sans risque
- Tester d'autres périodes (2015-2020) et des portefeuilles mixtes IA + renouvelables
