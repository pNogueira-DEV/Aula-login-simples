from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

#Carregar as variáveis de ambiente 
load_dotenv()

Base = declarative_base()


#Tabela de usuario
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, unique=True, nullable=False)
    senha = Column(String, nullable=False)
    nome = Column(String, nullable=False)



DATABASE_URL = os.getenv("DATABASE_URL")


#Conexão com o db
engine = create_engine(DATABASE_URL)

Session = sessionmaker(bind=engine) 

#função para o fastapi ter a conexao com o db
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()