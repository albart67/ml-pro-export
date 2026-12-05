# Formation ML-PRO (Guillaume Saint-Cirgue) — codes et notebooks

Dépôt personnel regroupant les codes et notebooks Python de la formation Data Science / ML-PRO. Langue de travail : **français**. Quand je pose une question sur un module, explique d'abord l'idée, puis le code, en restant proche du style du cours.

## Environnement
- Windows + Ubuntu (WSL), édition sous VS Code. Chemin WSL : `/home/alain/ML-PRO/formation_ml_pro`.
- Chaque module a généralement son propre environnement : `pyproject.toml` + `uv.lock` (outil `uv`) ou `poetry.lock` (Poetry), et un `.venv` local.
- **Ne jamais lire ni indexer les `.venv`, `__pycache__`, `mlartifacts`, `*.joblib`, `mlflow.db`** : ils sont volumineux et ne contiennent pas de code de cours. Exclure ces chemins de toute recherche.
- Chaque sous-dossier de module contient son propre `.git` (dépôts imbriqués) : faire les opérations Git depuis le module concerné.
- Les notebooks `.ipynb` contiennent des sorties lourdes ; pour les lire, préférer les cellules de code et de texte.

## Plan des modules
| Dossier | Contenu |
|---|---|
| `1.2-Python-et-ses-frameworks` | Hands-on NumPy, Pandas, Matplotlib, SciPy, scikit-learn ; Streamlit |
| `1.5-methodologie-de-l-IA` | Analyse de données, hypothèses, preprocessing, modélisation, évaluation, projets finaux |
| `1.6-Programme-d-entrainement-Python` | Cours débutant / intermédiaire / avancé, examens, corrections |
| `2.1-Statistiques-et-Probabilites`, `2.4-Statistiques-et-Probabilites`, `stats_proba` | Stats descriptives, probabilités, lois, échantillonnage, tests (`2.1`, `2.4` et `stats_proba` semblent se recouper) |
| `2.3-Calcul-et-Analyse` | Fonctions, dérivées, intégrales, suites et séries, récurrence, distances |
| `3.1-Modeles-lineaires` | Régression linéaire, classification linéaire, modèles avancés |
| `3.2-Arbres-de-decision` | Classification, régression, notions supplémentaires, ID3 from scratch |
| `3.3-K-Nearest-Neighbors` | Classifier, Regressor, algorithmes de recherche de voisins, projet |
| `3.4-Support-Vector-Machines` | SVC, SVR, Nu-SVM |
| `3.8-Clustering` | KMeans, Hierarchical, DBSCAN, OPTICS, MeanShift, Affinity Propagation, Spectral |
| `3.11-Time-Series` | (vide, README seulement) |
| `S-rie-temporelles` | TP01–TP08 : bases, AR/MA, ARIMA/SARIMA, Box-Jenkins, Holt-Winters, ML, DL probabiliste |
| `4.1-Reseaux-de-neurones-artificiels-ANN` | Notebooks 01–09 : ANN, batch, activations, init, BatchNorm, Dropout, optimiseurs, multiclasse, régression |
| `4.2-Reseaux-de-neurones-convolutifs` | CNN : codes PyTorch (essentiels) et Keras (optionnels) |
| `5.3-ML-FLOW` | Suivi d'expériences MLflow |
| `Apprentissage-Par-Renforcement---Q-Learning` | TD1 Q-Learning |
| `Formation-FastAPI` | Premiers pas, SQLAlchemy, authentification |
| `Formation-Docker` | 5 projets : uv/Linux, Streamlit, TODO et ML avion en docker-compose |
| `projets_personnel` | Projets perso (smart building, jeu de combat, fruit-manager, test) |

## Conventions de travail
- Avant de modifier un notebook, dire quelle cellule change et pourquoi ; ne pas réexécuter tout un notebook sans demande (certains sont longs).
- Proposer de nettoyer les sorties (`jupyter nbconvert --clear-output --inplace`) avant tout commit.
- Pour exécuter du code d'un module, utiliser son environnement (`uv run ...` ou `poetry run ...` depuis le dossier du module).
