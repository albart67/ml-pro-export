# Corrigés des TP01 à TP08 (séries temporelles)

Les énoncés `../TPxx_*.ipynb` restent vierges : les solutions sont dans ces copies `*_corrige.ipynb`.
Les sorties ont été nettoyées avant le commit ; ré-exécutez avec `uv run jupyter lab` depuis `S-rie-temporelles`
(`FAST_RUN=1` pour une version rapide). Les notebooks trouvent les données dans `../data`.

Tous les exercices passent leurs `assert` (0 erreur, exécution du 2026-12-05, mode rapide ; TP04, TP06, TP08 aussi en mode complet).

## Ce qui bloquait
- **Dépendances manquantes** : TP06 à TP08 importent `lightgbm`, `torch` et `scikit-learn`, absents du `pyproject.toml`
  (ajoutés, avec `ipykernel` en dépendance de dev).
- **Jour incomplet** (TP01, TP02) : le fichier s'arrête au 2026-06-30 23:00 UTC, soit le 2026-07-01 01:00 à Paris.
  Le passage en heure de Paris crée un 2739e jour de 2 heures, et les `assert` (2738 jours, 365 jours de test) échouent.
  Correctif : `temp = temp.loc[:"2026-06-30"]` (TP01 exercice 2, TP02 cellule utilitaire).
- **Données manquantes** : `data/france_regional_electricity_hourly.csv.gz` (TP07, partie A) n'est pas dans le dépôt.
  Sur votre machine, la cellule de chargement le télécharge seule depuis l'API ODRE + Open-Meteo (environ 2 min).
  Ici l'accès à ces API était bloqué : la partie A a été vérifiée sur des données régionales **synthétiques**,
  ses chiffres ne valent donc rien tant que vous ne l'avez pas ré-exécutée.

## Résumé de chaque TP (chiffres obtenus)
| TP | Idée | Résultat clé |
|---|---|---|
| 01 Bases | Heure locale, rééchantillonnage, décomposition STL, références naïves, MAE/RMSE/MAPE, ADF/KPSS | Température : naïve 1,30 °C, MA(7) 2,28, naïve saisonnière 3,01 ; F_S = 0,90 ; demande : « comme hier » 2,15 GW bat « comme la semaine dernière » 3,30 GW |
| 02 AR/MA | Simuler AR(1)/MA(1), ACF/PACF, moindres carrés = AutoReg, anomalie de température | AR(3) sur l'anomalie : 1,21 °C à J+1 (naïve 1,30), 2,70 °C à J+7 (naïve 3,38) |
| 03 ARIMA/SARIMA/SARIMAX | Maximum de vraisemblance, AIC, intervalles, SARIMA(1,0,1)(0,1,1)7, degrés-jours HDD/CDD | MAE J+1 au T1 2026 : SARIMAX 1,02 GW, SARIMA 1,37, naïve 2,21, naïve saisonnière 4,99 |
| 04 Box-Jenkins | Observer, différencier (ADF), lire ACF/PACF, grille d'AIC, Ljung-Box, prévoir | (1,1) choisi par AIC ; résidus pas tout à fait blancs (jours fériés) ; vague de froid du 4 au 7 janv. hors intervalle ; origine glissante : SARIMA 3,34 contre 4,12 GW |
| 05 Holt-Winters | Lissage simple, Holt, Holt-Winters additif hebdomadaire | α ≈ 1, γ ≈ 0 ; Holt-Winters 1,52 GW, entre SARIMA (1,37) et la naïve (2,21) |
| 06 ML | Features sans fuite (retards ≥ 24 h), test de perturbation, LightGBM, walk-forward, fuites | LightGBM 1 102 MW (2,05 %) contre RTE 1 609 MW ; K-fold mélangé trop optimiste (756 contre 859 MW) ; direct bat récursif à h = 24 (1 706 contre 2 891 MW) |
| 07 DL et probabiliste | MLP global contre local, pinball loss, LightGBM quantile, conformal split, Winkler, CQR | Partie B (mode rapide) : quantile 69,7 % de couverture, conformal 72,9 % pour un intervalle plus étroit ; couverture la plus faible vers 19 h |
| 08 Rapport | Plis mensuels, MASE, Diebold-Mariano, modes d'échec, combinaison, conformal glissant | LightGBM 1 076 MW (MASE 0,43) contre RTE 1 587 ; DM = -10,7 ; conformal glissant 80,2 % de couverture |

Les questions en texte libre (TP06, TP07, TP08) ont une réponse rédigée dans les cellules Markdown correspondantes.
Rappel : la température utilisée est la valeur observée (oracle), donc l'avantage sur RTE est surestimé.
