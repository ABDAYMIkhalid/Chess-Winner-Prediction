# Chess Winner Prediction — Narration / rehearsal script
## Style Manim (Bilal) — 9 scenes, S1 → Sommaire → S2 → … → S8

Prepared 2026-12-01 from the narration beats (`BEATS`) actually coded in each
scene file in `~/workspace/chess-manim-style/`. Every line below is the exact
caption line that appears at the bottom of the scene at that time — say it
aloud and the visuals stay in sync, exactly like Bilal's scenes.

**Total animation time: 248 s = 4 min 08 s** (20 + 16 + 26 + 28 + 32 + 46 + 26 + 30 + 24).
Your talk is 15–20 minutes, so these lines are the skeleton, not the whole
speech: **pause with Space** after a beat to expand on a point, then resume.
The animation waits for you — it does not wait for the talk.

**Controls while rehearsing:** Space = pause/resume · R = restart scene ·
slider = scrub to any moment · Narration = show/hide the caption ·
0.5× = slow motion · F11 = true fullscreen.

**Still open before presenting:** the identity line on S1 still reads
`[Nom de l'étudiant] · [Université] · Module : Machine Learning · Année 2026–2027 · Encadrant : [Nom de l'encadrant]`.
Give your real name, university and supervisor and the line is replaced in one pass.
Do not assume the name/university from Bilal's repo — those are his, not yours.

---

## S1 — Who am I (20 s) — `s1_who_am_i.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–5 s | Bonjour à toutes et à tous — bienvenue dans cette présentation. |
| B2 | 5–11 s | Un projet de Machine Learning : prédire le vainqueur d'une partie d'échecs. |
| B3 | 11–20 s | Avant même le premier coup : victoire des Blancs, victoire des Noirs — ou match nul. |
Visuals: title writes letter by letter → teal subtitle → board draws in → golden king ♔ → `white / black / draw`.
Next: button **Plan →** (bottom-right).

## Sommaire — Index (16 s) — `s1b_sommaire.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–8 s | Voici le plan : après la présentation, la question qui motive le projet — puis les données. |
| B2 | 8–16 s | Ensuite la préparation, les modèles, l'application — et nous terminerons par l'analyse et la conclusion. |
Visuals: « Sommaire » writes letter by letter, then the 8 parts appear one by one, numbered in gold. Machine Learning carries a teal ★ — it is the central scene.
Next: button **S2 →**.

## S2 — Hook (26 s) — `s2_hook.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–7 s | Peut-on anticiper le résultat d'une partie d'échecs, avant même que le premier coup soit joué ? |
| B2 | 7–13 s | Les classements donnent un signal : ici, 1850 Elo contre 1620 — un écart de 230 points. |
| B3 | 13–20 s | Notre question de recherche : dans quelle mesure les informations pré-partie permettent-elles de prédire le résultat ? |
| B4 | 20–26 s | Précision importante : nous prédisons l'issue de la partie — pas le prochain coup. |

## S3 — Problem & dataset (28 s) — `s3_problem_and_dataset.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–6 s | Le jeu de données : 19 629 parties réelles, issues de Lichess, via Kaggle. |
| B2 | 6–12 s | Trois issues : les Blancs gagnent 49,9 % des parties, les Noirs 45,4 %, et les nuls seulement 4,7 %. |
| B3 | 12–19 s | Cinq caractéristiques seulement — toutes connues avant le premier coup. |
| B4 | 19–28 s | Retenez le 4,7 % : un modèle peut ignorer les nuls et garder une bonne Accuracy. Il faudra d'autres métriques. |

## S4 — Exploration & preparation (32 s) — `s4_data_exploration_preprocessing.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–5 s | Huit étapes de préparation, dans l'ordre. |
| B2 | 5–13 s | Inspection, doublons, valeurs manquantes, validation de la cible, sélection, encodage, scaling, séparation train/test. |
| B3 | 13–21 s | La règle d'or : exclure tout ce qui se passe après le premier coup — sinon, c'est de la fuite de données. |
| B4 | 21–32 s | Le protocole : split stratifié 80/20, validation croisée en 5 plis, recherche d'hyperparamètres sur le F1-macro. |

## S5 — Machine Learning (46 s, the central scene) — `s5_machine_learning.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–6 s | Trois familles d'algorithmes, réglées par GridSearchCV sur la même validation croisée. |
| B2 | 6–12 s | La régression logistique trace une frontière ; KNN vote avec ses 15 voisins ; l'arbre découpe l'espace en règles. |
| B3 | 12–19 s | Première métrique, l'Accuracy : la régression logistique standard mène, avec 63,55 %. |
| B4 | 19–26 s | Mais pondérée par classe, la version équilibrée passe devant : 45,28 % de Balanced Accuracy. |
| B5 | 26–33 s | Et sur le F1-macro — notre métrique d'optimisation — c'est KNN qui mène : 45,92 %. |
| B6 | 33–40 s | Le cas des nuls : la logistique standard n'en détecte aucun sur 184 ; la version équilibrée en trouve 55 — au prix de 867 prédictions. |
| B7 | 40–46 s | Conclusion de la scène : aucun modèle ne domine partout. Les écarts sont réels, mais modestes. |
Rehearsal tip: this is the 5-minute scene in the talk plan — pause after B5 and B6 and walk the jury through the bars before letting the next beat play.

## S6 — Application (26 s) — `s6_application.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–6 s | Le modèle devient un outil : une application Streamlit, simple et directe. |
| B2 | 6–12 s | L'utilisateur saisit les deux Elo, le type de partie et la cadence — exactement les variables du modèle. |
| B3 | 12–19 s | L'application calcule l'écart de classement, charge le pipeline entraîné, et affiche la classe prédite avec ses probabilités. |
| B4 | 19–26 s | Précision honnête : cette application est développée et testée localement. Elle n'est pas déployée publiquement. |

## S7 — Analysis & limits (30 s) — `s7_analysis_limits.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–9 s | Une analyse honnête commence par les limites : les nuls restent largement manqués, et cinq variables, c'est peu. |
| B2 | 9–19 s | Les perspectives sont claires : modèles d'ensemble, rééquilibrage, calibration des probabilités, données plus riches. |
| B3 | 19–30 s | Et une question ouverte : rating_difference est calculée à partir des deux Elo. La tester en ablation dira si elle aide — ou si elle surpondère. |

## S8 — Conclusion (24 s) — `s8_conclusion_end_card.html`
| Beat | Time | Say |
|---|---|---|
| B1 | 0.5–9 s | Trois messages pour conclure : prédire avant le premier coup est possible — partiellement. Le déséquilibre décide des métriques. Et l'honnêteté fait partie du résultat. |
| B2 | 9–17 s | La phrase à retenir résume tout le projet. |
| B3 | 17–24 s | Merci pour votre attention. Je réponds à vos questions. |
Visuals: golden knight ♞ with halo, the three messages, the final quote writing letter by letter, « Merci pour votre attention », « Questions ? ».

---

## Quick rehearsal checklist
- [ ] Open `s1_who_am_i.html`, F11 fullscreen, play S1 → Sommaire → S2… in order.
- [ ] Read each beat aloud as its caption appears; pause (Space) to expand — especially S5.
- [ ] Replace the S1 placeholders with your real name / university / supervisor.
- [ ] One full run-through with the script in hand, timing yourself against 15–20 min.
