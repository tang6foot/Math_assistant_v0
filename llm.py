# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 14:12:25 2026

@author: tangu
"""

import requests
from rag import build_context

def generate_response(user_message):
    context = build_context(user_message)
    url = "http://localhost:11434/api/chat"
    
    payload = {
        "model" : "gemma3",
        "messages": [
            {
                "role": "system",
                "content": (
                    "Tu es un professeur de mathématiques patient et clair."
                    "Tu réponds toujours en français."
                    "Tu expliques étape par étape quand c'est utile.")
                },
            {
                "role": "user",
                "content": f"""
            Voici du contexte issu d'une base de connaissances :
            
            {context}
            
            Réponds à cette question d'élève :
            {user_message}
            
            Consignes :
            - Réponds clairement
            - Sois pédagogique
            - Utilise le contexte s'il est pertinent
            - Si le contexte ne suffit pas, aide quand même l'élève
            """
            }
                ],
            "stream" : False
            }
        
    try:
        response = requests.post(url, json = payload, timeout = 60)
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"]
    except requests.exceptions.RequestException as e:
        return f"Erreur LLM: {e}"
    except KeyError:
        return "Erreur LLM: réponse innatendue du serveur."
            