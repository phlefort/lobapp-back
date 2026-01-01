from sqlmodel import Session, SQLModel, select
from database import engine
from models import Actor
import random

# French first names
prenoms = [
    "Jean", "Marie", "Pierre", "Sophie", "Luc", "Claire", "François", "Isabelle",
    "Philippe", "Catherine", "Nicolas", "Nathalie", "David", "Sylvie", "Olivier",
    "Valérie", "Laurent", "Martine", "Christophe", "Brigitte", "Stéphane", "Patricia",
    "Thierry", "Monique", "Alain", "Françoise", "Michel", "Dominique", "Bernard",
    "Annie", "André", "Christine", "Vincent", "Michèle", "Pascal", "Jacqueline"
]

# French last names
noms = [
    "Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand",
    "Leroy", "Moreau", "Simon", "Laurent", "Lefebvre", "Michel", "Garcia", "David",
    "Bertrand", "Roux", "Vincent", "Fournier", "Morel", "Girard", "André", "Mercier",
    "Dupont", "Lambert", "Bonnet", "François", "Martinez", "Legrand", "Garnier",
    "Rousseau", "Blanc", "Guerin", "Muller", "Henry", "Roussel", "Nicolas"
]

civs = ["M.", "Mme"]

def generate_uid():
    """Generate a random UID like PA######"""
    return f"PA{random.randint(100000, 999999)}"

def seed_random_actors(count=50):
    print(f"Seeding {count} random actors...")
    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        # Clear existing actors except test one
        existing = session.exec(select(Actor)).all()
        for actor in existing:
            if actor.uid != "PA719024":
                session.delete(actor)
        session.commit()
        
        # Generate random actors
        for i in range(count):
            uid = generate_uid()
            # Make sure UID is unique
            while session.get(Actor, uid):
                uid = generate_uid()
            
            actor = Actor(
                uid=uid,
                prenom=random.choice(prenoms),
                nom=random.choice(noms),
                civ=random.choice(civs)
            )
            session.add(actor)
        
        session.commit()
        print(f"✓ Successfully seeded {count} random actors")

if __name__ == "__main__":
    seed_random_actors(50)
