# Polynôme de degré 2 avec 2 variables : $(x_1, x_2)$

## Formule :
$
P(x_1, x_2) = a_1 x_1^2 + a_2 x_1 x_2 + a_3 x_2^2 + a_4 x_1 + a_5 x_2 + a_6
$

## Nombre de termes :
**6 termes**

---

# Polynôme de degré 2 avec 3 variables : $(x_1, x_2, x_3)$

## Formule :
$P(x_1, x_2, x_3) = a_1 x_1^2 + a_2 x_1 x_2 + a_3 x_1 x_3 + a_4 x_2^2 + a_5 x_2 x_3 + a_6 x_3^2 + a_7 x_1 + a_8 x_2 + a_9 x_3 + a_{10}$

## Nombre de termes :
**10 termes**

---

# Formule générale pour le nombre de termes

Pour N variables dans un polynôme de degré 2, le nombre total de termes est donné par :

$
T(N) = \frac{(N + 1)(N + 2)}{2}
$

## Justification de la formule :

- Un terme de degré 2 est une combinaison des \( N \) variables où la somme des exposants ne dépasse pas 2.  
- Ceci inclut :
  1. N termes pour les combinaisons croisées $( x_i x_j )$, avec $i \neq j $.
  2. N termes pour les carrés $x_i^2$.
  3. 1 terme constant $ a_0 $.

Cette formule est obtenue en calculant le nombre de combinaisons avec répétition de degré $\leq 2 $.



# Polynôme de degré 3 avec 2 variables : $(x_1, x_2)$

## Formule :
$
P(x_1, x_2) = a_1 x_1^3 + a_2 x_1^2 x_2 + a_3 x_1 x_2^2 + a_4 x_2^3 + a_5 x_1^2 + a_6 x_1 x_2 + a_7 x_2^2 + a_8 x_1 + a_9 x_2 + a_{10} $

## Nombre de termes :
**10 termes**

---

# Polynôme de degré 3 avec 3 variables : $(x_1, x_2, x_3)$

## Formule :
$
P(x_1, x_2, x_3) = a_1 x_1^3 + a_2 x_1^2 x_2 + a_3 x_1^2 x_3 + a_4 x_1 x_2^2 + a_5 x_1 x_2 x_3 + a_6 x_1 x_3^2 + a_7 x_2^3 + a_8 x_2^2 x_3 + a_9 x_2 x_3^2 + a_{10} x_3^3 + a_{11} x_1^2 + a_{12} x_1 x_2 + a_{13} x_1 x_3 + a_{14} x_2^2 + a_{15} x_2 x_3 + a_{16} x_3^2 + a_{17} x_1 + a_{18} x_2 + a_{19} x_3 + a_{20}$

## Nombre de termes :
**20 termes**

---

# Formule générale pour le nombre de termes

Pour \( N \) variables dans un polynôme de degré 3, le nombre total de termes est donné par :

$
T(N) = \frac{(N + 1)(N + 2)(N + 3)}{6}
$

## Justification de la formule :

- Un terme de degré 3 est une combinaison des \( N \) variables où la somme des exposants ne dépasse pas 3.  
- Ceci inclut :
  1. Les termes de degré 3 (cubiques), de la forme $ x_i^3, x_i^2 x_j, x_i x_j x_k, $ etc.
  2. Les termes de degré 2 (quadratiques), comme dans un polynôme de degré 2.
  3. Les termes de degré 1 (linéaires).
  4. Le terme constant $ a_0 $.

Cette formule est obtenue en calculant le nombre de combinaisons avec répétition de degré $ \leq 3 $.



# Formule générale pour le nombre de termes d'un polynôme de degré \(D\) en \(N\) variables

Pour calculer le nombre total de termes d’un polynôme de degré \(D\) avec \(N\) variables, la formule générale est donnée par :

$
T(N, D) = \binom{N + D}{D} = \frac{(N + D)!}{N! \, D!}
$

## Explications :
1. \(T(N, D)\) représente le nombre total de termes dans le polynôme.
2. La formule utilise le **coefficient binomial** $\binom{N + D}{D}$, qui correspond au nombre de façons de distribuer \(D\) degrés parmi \(N\) variables (avec répétition autorisée).
3. Les termes incluent toutes les combinaisons où la somme des degrés des variables dans chaque monôme est $\leq D$.

---

## Exemples

### Exemple 1 : \(N = 2\), \(D = 2\)
$
T(2, 2) = \binom{2 + 2}{2} = \binom{4}{2} = \frac{4 \cdot 3}{2} = 6
$

Les termes sont : \(1, x_1, x_2, x_1^2, x_1 x_2, x_2^2\).

---

### Exemple 2 : \(N = 3\), \(D = 3\)
$
T(3, 3) = \binom{3 + 3}{3} = \binom{6}{3} = \frac{6 \cdot 5 \cdot 4}{3 \cdot 2 \cdot 1} = 20
$

Les termes sont : \(1, x_1, x_2, x_3, x_1^2, x_1 x_2, x_1 x_3, x_2^2, x_2 x_3, x_3^2, x_1^3, x_1^2 x_2, \dots\).

---

## Formule Générale Résumée
$
T(N, D) = \binom{N + D}{D} = \frac{(N + D)!}{N! \, D!}
$

Cette formule fonctionne pour tout \(N \geq 1\) et \(D \geq 0\).
