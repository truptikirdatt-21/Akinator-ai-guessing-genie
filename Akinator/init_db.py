import sqlite3

def init_db():
    conn = sqlite3.connect('genie.db')
    cursor = conn.cursor()

    # Reset tables
    cursor.execute('DROP TABLE IF EXISTS categories')
    cursor.execute('DROP TABLE IF EXISTS questions')
    cursor.execute('DROP TABLE IF EXISTS items')
    cursor.execute('DROP TABLE IF EXISTS traits')

    # Create Schema
    cursor.execute('CREATE TABLE categories (id INTEGER PRIMARY KEY, name TEXT UNIQUE)')
    cursor.execute('CREATE TABLE questions (id TEXT PRIMARY KEY, category_id INTEGER, text TEXT)')
    cursor.execute('CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT, category_id INTEGER)')
    cursor.execute('CREATE TABLE traits (item_id INTEGER, q_id TEXT, value REAL)')

    # 1. Categories
    cats = [('Characters',), ('Movies',), ('Fruits',)]
    cursor.executemany('INSERT INTO categories (name) VALUES (?)', cats)
    conn.commit()

    cursor.execute("SELECT id, name FROM categories")
    cat_map = {name: id for id, name in cursor.fetchall()}

    # 2. Questions (6 per category)
    questions = [
        ('c1', cat_map['Characters'], 'Is the character real?'),
        ('c2', cat_map['Characters'], 'Is it a superhero?'),
        ('c3', cat_map['Characters'], 'Does it use magic?'),
        ('c4', cat_map['Characters'], 'Is it a villain?'),
        ('c5', cat_map['Characters'], 'Is it from an Anime?'),
        ('c6', cat_map['Characters'], 'Does it wear a mask?'),
        
        ('m1', cat_map['Movies'], 'Is it an animated movie?'),
        ('m2', cat_map['Movies'], 'Does it take place in space?'),
        ('m3', cat_map['Movies'], 'Is it a horror movie?'),
        ('m4', cat_map['Movies'], 'Is it based on a true story?'),
        ('m5', cat_map['Movies'], 'Is it an action movie?'),
        ('m6', cat_map['Movies'], 'Was it made before 2010?'),
        
        ('f1', cat_map['Fruits'], 'Is the fruit red?'),
        ('f2', cat_map['Fruits'], 'Is it a citrus fruit?'),
        ('f3', cat_map['Fruits'], 'Does it grow on a tree?'),
        ('f4', cat_map['Fruits'], 'Do you eat the skin?'),
        ('f5', cat_map['Fruits'], 'Is it tropical?'),
        ('f6', cat_map['Fruits'], 'Is it crunchy?')
    ]
    cursor.executemany('INSERT INTO questions VALUES (?, ?, ?)', questions)

    # 3. Expanded Dataset
    seed_data = [
        # --- CHARACTERS ---
        ('Iron Man', 'Characters', {'c1':0, 'c2':1, 'c3':0, 'c4':0, 'c5':0, 'c6':1}),
        ('Spider-Man', 'Characters', {'c1':0, 'c2':1, 'c3':0, 'c4':0, 'c5':0, 'c6':1}),
        ('Harry Potter', 'Characters', {'c1':0, 'c2':0, 'c3':1, 'c4':0, 'c5':0, 'c6':0}),
        ('Joker', 'Characters', {'c1':0, 'c2':0, 'c3':0, 'c4':1, 'c5':0, 'c6':0}),
        ('Naruto', 'Characters', {'c1':0, 'c2':0, 'c3':0, 'c4':0, 'c5':1, 'c6':0}),
        ('Elon Musk', 'Characters', {'c1':1, 'c2':0, 'c3':0, 'c4':0, 'c5':0, 'c6':0}),
        ('Goku', 'Characters', {'c1':0, 'c2':1, 'c3':0, 'c4':0, 'c5':1, 'c6':0}),
        
        # --- MOVIES ---
        ('Finding Nemo', 'Movies', {'m1':1, 'm2':0, 'm3':0, 'm4':0, 'm5':0, 'm6':1}),
        ('Star Wars', 'Movies', {'m1':0, 'm2':1, 'm3':0, 'm4':0, 'm5':1, 'm6':1}),
        ('The Conjuring', 'Movies', {'m1':0, 'm2':0, 'm3':1, 'm4':1, 'm5':0, 'm6':0}),
        ('Interstellar', 'Movies', {'m1':0, 'm2':1, 'm3':0, 'm4':0, 'm5':0, 'm6':0}),
        ('Toy Story', 'Movies', {'m1':1, 'm2':0, 'm3':0, 'm4':0, 'm5':0, 'm6':1}),
        ('Titanic', 'Movies', {'m1':0, 'm2':0, 'm3':0, 'm4':1, 'm5':0, 'm6':1}),
        ('Inception', 'Movies', {'m1':0, 'm2':0, 'm3':0, 'm4':0, 'm5':1, 'm6':1}),
        
        # --- FRUITS ---
        ('Apple', 'Fruits', {'f1':1, 'f2':0, 'f3':1, 'f4':1, 'f5':0, 'f6':1}),
        ('Lemon', 'Fruits', {'f1':0, 'f2':1, 'f3':1, 'f4':0, 'f5':0, 'f6':0}),
        ('Banana', 'Fruits', {'f1':0, 'f2':0, 'f3':1, 'f4':0, 'f5':1, 'f6':0}),
        ('Mango', 'Fruits', {'f1':0, 'f2':0, 'f3':1, 'f4':0, 'f5':1, 'f6':0}),
        ('Strawberry', 'Fruits', {'f1':1, 'f2':0, 'f3':0, 'f4':1, 'f5':0, 'f6':0}),
        ('Watermelon', 'Fruits', {'f1':0, 'f2':0, 'f3':0, 'f4':0, 'f5':0, 'f6':1}),
        ('Orange', 'Fruits', {'f1':0, 'f2':1, 'f3':1, 'f4':0, 'f5':0, 'f6':0})
    ]

    for name, cname, traits in seed_data:
        cursor.execute('INSERT INTO items (name, category_id) VALUES (?, ?)', (name, cat_map[cname]))
        iid = cursor.lastrowid
        for qid, val in traits.items():
            cursor.execute('INSERT INTO traits VALUES (?, ?, ?)', (iid, qid, val))

    conn.commit()
    conn.close()
    print("✅ Database refreshed with 20+ items!")

if __name__ == "__main__":
    init_db()