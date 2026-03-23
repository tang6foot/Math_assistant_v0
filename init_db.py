# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 13:55:49 2026

@author: tangu
"""

from database import create_table, insert_knowledge

create_table()

# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 14:04:13 2026

@author: tangu
"""

import random
import math

import random
import math

import random
import math

def generate_bac_math_dataset(n=1000, seed=42):
    random.seed(seed)
    sample_data = []
    seen = set()

    def add_question(question, answer, topic, difficulty):
        key = (question, answer, topic, difficulty)
        if key not in seen:
            seen.add(key)
            sample_data.append((question, answer, topic, difficulty))

    while len(sample_data) < n:
        family = random.choice([
            "fonction_affine",
            "fonction_second_degre",
            "derivee",
            "primitive",
            "suite_arithmetique",
            "suite_geometrique",
            "probabilites",
            "loi_binomiale",
            "geometrie_vecteurs",
            "produit_scalaire",
            "exponentielle",
            "logarithme",
            "trigonometrie",
            "pourcentage_evolution",
            "equation"
        ])

        if family == "fonction_affine":
            a = random.choice([i for i in range(-8, 9) if i != 0])
            b = random.randint(-10, 10)
            x = random.randint(-5, 5)
            question = f"Soit f(x) = {a}x + {b}. Calculer f({x})."
            answer = str(a * x + b)
            add_question(question, answer, "fonctions", "facile")

        elif family == "fonction_second_degre":
            a = random.choice([1, 2, 3, -1, -2])
            alpha = random.randint(-5, 5)
            beta = random.randint(-10, 10)
            b = -2 * a * alpha
            c = a * alpha * alpha + beta
            question = f"Soit f(x) = {a}x² + {b}x + {c}. Donner les coordonnées du sommet."
            answer = f"S({alpha} ; {beta})"
            add_question(question, answer, "second degré", "moyen")

        elif family == "derivee":
            a = random.randint(1, 6)
            n_deg = random.randint(2, 5)
            question = f"Déterminer la dérivée de f(x) = {a}x^{n_deg}."
            if n_deg - 1 == 1:
                answer = f"f'(x) = {a*n_deg}x"
            else:
                answer = f"f'(x) = {a*n_deg}x^{n_deg-1}"
            add_question(question, answer, "dérivation", "facile")

        elif family == "primitive":
            a = random.randint(1, 8)
            n_deg = random.randint(1, 4)
            p = n_deg + 1
            question = f"Donner une primitive de f(x) = {a}x^{n_deg} sur ℝ."
            answer = f"F(x) = ({a}/{p})x^{p} + C"
            add_question(question, answer, "primitives", "moyen")

        elif family == "suite_arithmetique":
            u0 = random.randint(-20, 20)
            r = random.choice([i for i in range(-10, 11) if i != 0])
            n_val = random.randint(2, 15)
            question = f"Une suite arithmétique vérifie u₀ = {u0} et sa raison est {r}. Calculer u_{n_val}."
            answer = f"u_{n_val} = {u0 + n_val * r}"
            add_question(question, answer, "suites", "facile")

        elif family == "suite_geometrique":
            u0 = random.randint(1, 5)
            q = random.choice([2, 3, 0.5, -2])
            n_val = random.randint(2, 8)
            question = f"Une suite géométrique vérifie u₀ = {u0} et q = {q}. Calculer u_{n_val}."
            answer = f"u_{n_val} = {u0 * (q ** n_val)}"
            add_question(question, answer, "suites", "moyen")

        elif family == "probabilites":
            total = random.choice([20, 40, 50, 100])
            success = random.randint(1, total - 1)
            g = math.gcd(success, total)
            question = f"Dans une population de {total} individus, {success} possèdent une certaine caractéristique. On choisit un individu au hasard. Quelle est la probabilité qu’il possède cette caractéristique ?"
            answer = f"{success // g}/{total // g}"
            add_question(question, answer, "probabilités", "facile")

        elif family == "loi_binomiale":
            n_trials = random.randint(3, 12)
            p = random.choice([0.2, 0.25, 0.3, 0.4, 0.5])
            k = random.randint(0, n_trials)
            question = f"Soit X une variable aléatoire suivant la loi binomiale B({n_trials} ; {p}). Exprimer P(X = {k})."
            answer = f"P(X = {k}) = C({n_trials},{k}) × {p}^{k} × (1-{p})^{n_trials-k}"
            add_question(question, answer, "probabilités", "difficile")

        elif family == "geometrie_vecteurs":
            xa, ya = random.randint(-5, 5), random.randint(-5, 5)
            xb, yb = random.randint(-5, 5), random.randint(-5, 5)
            question = f"Dans un repère, A({xa} ; {ya}) et B({xb} ; {yb}). Déterminer les coordonnées du vecteur AB."
            answer = f"AB = ({xb - xa} ; {yb - ya})"
            add_question(question, answer, "géométrie repérée", "facile")

        elif family == "produit_scalaire":
            ux, uy = random.randint(-5, 5), random.randint(-5, 5)
            vx, vy = random.randint(-5, 5), random.randint(-5, 5)
            question = f"On considère u({ux} ; {uy}) et v({vx} ; {vy}). Calculer le produit scalaire u·v."
            answer = str(ux * vx + uy * vy)
            add_question(question, answer, "géométrie", "moyen")

        elif family == "exponentielle":
            a = random.randint(1, 6)
            question = f"Résoudre sur ℝ : e^x = {a}."
            answer = f"x = ln({a})"
            add_question(question, answer, "exponentielle", "moyen")

        elif family == "logarithme":
            a = random.choice([2, 3, 4, 5, 10])
            question = f"Résoudre sur ℝ : ln(x) = ln({a})."
            answer = f"x = {a}"
            add_question(question, answer, "logarithmes", "facile")

        elif family == "trigonometrie":
            angle = random.choice([0, 30, 45, 60, 90, 120, 135, 150, 180])
            values = {
                0: "0",
                30: "1/2",
                45: "√2/2",
                60: "√3/2",
                90: "1",
                120: "√3/2",
                135: "√2/2",
                150: "1/2",
                180: "0"
            }
            question = f"Donner la valeur exacte de sin({angle}°)."
            answer = values[angle]
            add_question(question, answer, "trigonométrie", "facile")

        elif family == "pourcentage_evolution":
            value = random.randint(50, 500)
            rate = random.choice([5, 10, 12, 15, 20, -10, -20])
            question = f"Une grandeur vaut {value}. Elle subit une évolution de {rate} %. Quelle est sa nouvelle valeur ?"
            answer = str(round(value * (1 + rate / 100), 2))
            add_question(question, answer, "pourcentages", "facile")

        elif family == "equation":
            a = random.choice([1, 2, 3, 4, 5])
            x_sol = random.randint(-6, 6)
            b = random.randint(-10, 10)
            c = a * x_sol + b
            question = f"Résoudre dans ℝ : {a}x + {b} = {c}."
            answer = f"x = {x_sol}"
            add_question(question, answer, "algèbre", "facile")

    return sample_data[:n]


sample_data = generate_bac_math_dataset(1000)

for question, answer, topic, difficulty in sample_data:
    insert_knowledge(question, answer, topic, difficulty)

print("Base mathématique initialisée avec succès.")