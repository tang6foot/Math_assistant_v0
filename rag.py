# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 14:08:40 2026

@author: tangu
"""

from database import search_knowledge

def build_context(user_query):
    results = search_knowledge(user_query)
    
    if not results:
        return "Aucune ressource précise trouvée dans la base"
    
    context = "Voici des ressources de cours ou d'exercices utiles: \n\n"
    
    for i, (question, answer, topic, difficulty) in enumerate(results, start=1):
        context += f"Exemple {i}:\n"
        context += f"Question: {question} \n"
        context += f"Answer: {answer} \n"
        context += f"Thème : {topic}\n"
        context += f"Niveau : {difficulty}\n\n"
        
    return context