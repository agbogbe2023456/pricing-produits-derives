# Pricing des Produits Dérivés — Monte Carlo & Black-Scholes

Projet réalisé en binôme dans le cadre du Master 1 AIMAF  
**Cours : Pricing des Produits Dérivés** — Université de Rouen  
**Auteurs :** AGBOGBE Kossi Bernardo Maimeur (22313171) & Mohamed Amine Iksi (22502697)

---

## Contenu du dépôt

| Fichier | Description |
|---|---|
| `agbogbe_amine.py` | Code source Python (tous les exercices) |
| `AGBOGBE-AMINE_pdf.pdf` | Rapport manuscrit avec développements théoriques |
| `Evaluation_2026.pdf` | Sujet du projet |

---

## Ce que couvre le projet

- **Exercice 1** — Simulation d'une loi discrète par inversion + convergence Monte Carlo avec IC 95%
- **Exercice 2** — Simulation par inversion de la fonction de répartition, vérification de E(X)=0
- **Exercice 3** — Minimum de deux exponentielles indépendantes, estimation de P(X≤Y)
- **Exercice 4** — Modèle de Black-Scholes : trajectoires exacte vs schéma d'Euler, pricing d'un call européen par Monte Carlo

---

## Librairies utilisées

```python
numpy
matplotlib
scipy
```

---

## Résultat clé

Prix Monte Carlo ≈ **10.40** vs Prix Black-Scholes ≈ **10.45** ✅
