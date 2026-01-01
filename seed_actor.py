from sqlmodel import Session, SQLModel
from database import engine
from models import Actor

def seed_actor():
    print("Dropping actor table if exists...")
    from sqlalchemy import text
    with Session(engine) as session:
        session.exec(text("DROP TABLE IF EXISTS actor"))
        session.commit()
    
    print("Creating tables if not exist...")
    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        print("Checking for actor PA719024...")
        actor = session.get(Actor, "PA719024")
        if not actor:
            print("Seeding actor PA719024...")
            new_actor = Actor(
                uid="PA719024",
                nom="TestNom",
                prenom="TestPrenom",
                civ="M."
            )
            session.add(new_actor)
            session.commit()
            print("Actor seeded.")
        else:
            print("Actor already exists.")

if __name__ == "__main__":
    seed_actor()
