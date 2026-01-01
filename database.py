from sqlmodel import create_engine, SQLModel, Session
import os

# Relative path to the database in the transformation folder
# Assuming the app is run from lobapp-back directory
SQLITE_FILE_NAME = "../lobapp-transformation/output_data/reconciliation.db"
SQLITE_URL = f"sqlite:///{SQLITE_FILE_NAME}"

connect_args = {"check_same_thread": False}
engine = create_engine(SQLITE_URL, connect_args=connect_args)

def get_session():
    with Session(engine) as session:
        yield session
