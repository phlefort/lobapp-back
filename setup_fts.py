import sqlite3
import os

DB_PATH = "../lobapp-transformation/output_data/reconciliation.db"

def setup_fts():
    if not os.path.exists(DB_PATH):
        print(f"DB not found at {DB_PATH}")
        return

    con = sqlite3.connect(DB_PATH)
    con.enable_load_extension(True)
    # FTS5 is usually built-in, but just in case
    
    cur = con.cursor()
    
    print("Enabling FTS5...")
    # Drop if exists to rebuild
    cur.execute("DROP TABLE IF EXISTS search_index")
    
    # Create table
    # UNINDEXED columns are available in return result but not searchable
    # We index 'title' and 'content'
    cur.execute("""
    CREATE VIRTUAL TABLE search_index USING fts5(
        title,
        content,
        source_type UNINDEXED, 
        source_id UNINDEXED
    )
    """)
    
    print("Indexing Dossiers...")
    cur.execute("""
    INSERT INTO search_index(title, content, source_type, source_id)
    SELECT title, COALESCE(normalized_title, ''), 'dossier', id FROM legislative_file
    """)

    print("Indexing Amendments...")
    # Concatenate objet and dispositif for content
    cur.execute("""
    INSERT INTO search_index(title, content, source_type, source_id)
    SELECT 
        'Amendement ' || COALESCE(numero, 'Sans numero'), 
        COALESCE(objet, '') || ' ' || COALESCE(dispositif, ''), 
        'amendment', 
        id 
    FROM amendment
    """)

    print("Indexing Questions...")
    cur.execute("""
    INSERT INTO search_index(title, content, source_type, source_id)
    SELECT 
        'Question ' || COALESCE(numero, 'Sans numero'), 
        COALESCE(question_texte, '') || ' ' || COALESCE(reponse_texte, ''), 
        'question', 
        id 
    FROM question_parlementaire
    """)
    
    con.commit()
    print("FTS5 Setup Complete.")
    
    # Verification
    try:
        res = cur.execute("SELECT highlight(search_index, 0, '<b>', '</b>'), source_type FROM search_index WHERE search_index MATCH 'nucleaire' LIMIT 5").fetchall()
        print("Test Query 'nucleaire':")
        for r in res:
            print(r)
    except Exception as e:
        print(f"Verification query failed: {e}")
        
    con.close()

if __name__ == "__main__":
    setup_fts()
