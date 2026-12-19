from agent import agent

phrases = [
    "Ajoute un cours de maths demain à 14h pendant 2h",
    "Qu'est-ce que j'ai de prévu vendredi ?",
    "Mets une réunion lundi prochain à 9h",
    "Crée un rendez-vous dentiste le 25 décembre à 16h30",
    "Mets un truc demain",
    "Quel temps fait-il à Tanger ?",
]

for p in phrases:
    print("\n>>", p)
    print(agent(p))
