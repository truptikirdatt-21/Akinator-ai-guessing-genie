import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database.json')

def load_db():
    with open(DB_PATH, 'r') as f:
        return json.load(f)

def get_next_question(history, db):
    asked_ids = [a['q_id'] for a in history]
    best_q = None
    min_dist = 1.0
    
    # Entropy: Find the question that splits the remaining characters 50/50
    for q_id in db['questions']:
        if q_id in asked_ids: continue
        
        # Calculate how many characters have 'Yes' (1.0) for this question
        yes_count = sum(1 for c in db['characters'] if c['traits'].get(q_id) == 1.0)
        ratio = yes_count / len(db['characters'])
        
        # We want ratio to be as close to 0.5 as possible
        dist = abs(0.5 - ratio)
        if dist < min_dist:
            min_dist = dist
            best_q = q_id
            
    return best_q

def calculate_rankings(history, db):
    rankings = []
    for char in db['characters']:
        score = 1.0
        for entry in history:
            q_id = entry['q_id']
            user_val = entry['val'] # 1.0, 0.0, 0.5, etc.
            char_val = char['traits'].get(q_id, 0.5)
            
            # Similarity score: higher match = higher multiplier
            match_factor = 1.0 - abs(user_val - char_val)
            score *= (match_factor + 0.1) 
            
        rankings.append({"name": char['name'], "score": score})
    
    rankings.sort(key=lambda x: x['score'], reverse=True)
    return rankings