# Agent de gestion d'emploi du temps : Membre 2 (IA et Function Calling)

Projet du module Fondamentaux de l'Intelligence Artificielle, groupe 7.

## Objectif
Comprendre des instructions en langage naturel et choisir automatiquement
la bonne fonction (`list_events` ou `create_event`) en extrayant le titre,
la date, l'heure et la durée. Les fonctions sont simulées : elles seront
remplacées par celles du membre 1 (Google Calendar API) lors de l'intégration.

## Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "GEMINI_API_KEY=ta_cle_ici" > .env
```
Clé gratuite : https://aistudio.google.com/apikey

## Utilisation
```bash
python agent.py         # 2 exemples
python test_agent.py    # 6 scénarios de test
```

## Fonctions (tools)
| Fonction | Paramètres |
|---|---|
| `list_events` | `date` (YYYY-MM-DD) |
| `create_event` | `title`, `date` (YYYY-MM-DD), `time` (HH:MM), `duration_minutes` (optionnel, 60 par défaut) |

## Tests
| Phrase | Résultat | Verdict |
|---|---|---|
| Ajoute un cours de maths demain à 14h pendant 2h | create_event, 14:00, 120 min | OK |
| Qu'est-ce que j'ai de prévu vendredi ? | list_events | OK |
| Mets une réunion lundi prochain à 9h | create_event, 09:00 | OK |
| Crée un rendez-vous dentiste le 25 décembre à 16h30 | create_event, 16:30 | OK |
| Mets un truc demain | question de clarification, aucune fonction | OK |
| Quel temps fait-il à Tanger ? | refus poli, aucune fonction | OK |

Résultats complets : `resultats_tests.txt`.

## Limites
- Fonctions simulées (pas encore de lien avec Google Calendar).
- Le modèle utilisé (Gemini) peut varier légèrement d'une exécution à l'autre.
