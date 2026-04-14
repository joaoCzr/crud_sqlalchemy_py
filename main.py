from sqlalchemy import create_engine, Column, String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine('sqlite:///meubanco.db')


Session = sessionmaker(bind=db)
Session = Session()


Base = declarative_base()

class Usuario(Base):
    __tablename__ =  "usuarios"


    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    email = Column("email", String)
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)

    def __init__(self, nome, email, senha, ativo = True):
            self.nome = nome
            self.email = email
            self.senha = senha
            self.ativo = ativo


class aluguelVeiculo(Base):
      __tablename__ ="aluguelveiculos"
      id = Column("id", Integer, primary_key=True, autoincrement=True)
      marca = Column("marca",String)
      modelo = Column("modelo", String)
      ano = Column("ano", Integer)
      dono = Column("dono",ForeignKey("usuarios.id"))


      





         












Base.metadata.create_all(bind=db)