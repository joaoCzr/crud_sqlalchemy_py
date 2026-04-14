from main import Usuario, Session, aluguelVeiculo





def criar_usuario():
    nome = str(input("digite seu nome: "))
    email = str(input("digite seu email: "))
    senha = str(input("digite sua senha: "))

    usuario = Usuario(nome=nome, email=email, senha=senha)
    Session.add(usuario)
    Session.commit()
    Session.refresh(usuario)
    print(usuario.id)
    return usuario

    


def alugar_carro(usuario):
    marca = str(input("qual a marca do veículo: "))
    modelo = str(input("qual é o modelo do veículo: "))
    ano = int(input("qual é o ano do veículo: "))


    aluguel = aluguelVeiculo(
        marca=marca,
        modelo=modelo,
        ano=ano,
        dono=usuario.id
        )
    
    Session.add(aluguel)
    Session.commit()

def lista_usuarios():
    lista = Session.query(aluguelVeiculo).all()
    for aluguel in lista:
        print(aluguel.id, aluguel.marca, aluguel.modelo, aluguel.ano, aluguel.dono)

def  deletar_alguel():
    int(input("Selecione qual aluguel deseja deletar"))
    lista = Session.query(aluguelVeiculo).all()
    for aluguel in lista:
        print(aluguel.id, aluguel.marca, aluguel.modelo, aluguel.ano, aluguel.dono)



print('''
         Para Criar usuario digite 1: 
         Para Alugar um Carro digite 2:
         Para ver a lista de Carros Alugados digite 3:     
       ''')

number = int(input("Selecione: "))

if number == 1:
    criar_usuario()
    print("usuario criado")


elif number ==2:
    usuario = criar_usuario()
    alugar_carro(usuario)
    print(f"carro alugado no nome de {usuario.nome}")

elif number ==3:
    lista_usuarios()

else:
    print("numero digitado não corresponde a uma escolha")

















 
    
