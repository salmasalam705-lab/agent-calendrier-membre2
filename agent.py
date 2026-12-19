from datetime import date
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()  # lit GEMINI_API_KEY dans le .env
MODEL = "gemini-3.5-flash-lite"

list_events_decl = {
    "name": "list_events",
    "description": "Consulter les événements du calendrier pour une date donnée.",
    "parameters": {
        "type": "object",
        "properties": {
            "date": {"type": "string", "description": "Date au format YYYY-MM-DD"}
        },
        "required": ["date"],
    },
}

create_event_decl = {
    "name": "create_event",
    "description": "Créer un événement dans le calendrier.",
    "parameters": {
        "type": "object",
        "properties": {
            "title": {"type": "string", "description": "Titre de l'événement"},
            "date": {"type": "string", "description": "Date au format YYYY-MM-DD"},
            "time": {"type": "string", "description": "Heure au format HH:MM (24h)"},
            "duration_minutes": {"type": "integer", "description": "Durée en minutes"},
        },
        "required": ["title", "date", "time"],
    },
}

# Fonctions simulées (le membre 1 fournira les vraies)
def list_events(date):
    return [{"title": "TP Cybersécurité", "time": "10:00"}]

def create_event(title, date, time, duration_minutes=60):
    return {"status": "ok", "title": title, "date": date, "time": time,
            "duration_minutes": duration_minutes}

FUNCTIONS = {"list_events": list_events, "create_event": create_event}

def agent(user_message):
    config = types.GenerateContentConfig(
        system_instruction=(
            f"Tu es un assistant d'emploi du temps. Aujourd'hui, nous sommes le {date.today()}. "
            "Convertis les dates relatives (demain, lundi prochain) en YYYY-MM-DD. "
            "Si l'utilisateur veut créer un événement mais que le titre précis ou l'heure manque, n'appelle AUCUNE fonction et pose une question pour obtenir l'information. N'invente jamais de titre ou d'heure. N'utilise list_events que si l'utilisateur demande explicitement ce qu'il a de prévu."
        ),
        tools=[types.Tool(function_declarations=[list_events_decl, create_event_decl])],
    )
    response = client.models.generate_content(
        model=MODEL, contents=user_message, config=config
    )
    if response.function_calls:
        fc = response.function_calls[0]
        print("Fonction choisie :", fc.name, dict(fc.args))
        return FUNCTIONS[fc.name](**fc.args)
    return response.text  # pas d'outil : question, info manquante ou hors sujet

if __name__ == "__main__":
    print(agent("Ajoute un cours de maths demain à 14h pendant 2h"))
    print(agent("Qu'est-ce que j'ai de prévu vendredi ?"))
