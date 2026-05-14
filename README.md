# Projeto Simples de Aluguel de Veículos com SQLAlchemy

Este é um projeto simples desenvolvido em Python com o objetivo de aplicar conceitos básicos de banco de dados utilizando o SQLAlchemy.

A proposta principal do código é praticar a criação de tabelas, inserção de dados, relacionamento entre tabelas e consultas simples em um banco SQLite.

## Objetivo do Projeto

O projeto simula um sistema básico de aluguel de veículos, onde é possível:

- Criar um usuário;
- Cadastrar um veículo alugado para esse usuário;
- Listar os veículos alugados;
- Trabalhar com relacionamento entre usuário e aluguel por meio de chave estrangeira.

Este código não tem como objetivo ser um sistema completo ou pronto para produção. Ele foi desenvolvido apenas para fins de estudo e aplicação prática da teoria.

## Tecnologias Utilizadas

- Python
- SQLAlchemy
- SQLite

## Conceitos Praticados

Durante o desenvolvimento do projeto, foram aplicados conceitos como:

- Criação de classes representando tabelas;
- Uso de `declarative_base`;
- Criação de engine com `create_engine`;
- Criação de sessão com `sessionmaker`;
- Inserção de dados no banco;
- Uso de `commit`;
- Uso de `refresh`;
- Consulta de dados com `query`;
- Relacionamento entre tabelas com `ForeignKey`.

## Estrutura das Tabelas

### Tabela `usuarios`

Armazena os dados dos usuários cadastrados.

Campos principais:

- `id`
- `nome`
- `email`
- `senha`
- `ativo`

### Tabela `aluguelveiculos`

Armazena os veículos alugados.

Campos principais:

- `id`
- `marca`
- `modelo`
- `ano`
- `dono`

O campo `dono` funciona como chave estrangeira, relacionando o aluguel de veículo com um usuário da tabela `usuarios`.

## Funcionalidades

### Criar usuário

Permite cadastrar um novo usuário informando:

- Nome;
- E-mail;
- Senha.

### Alugar veículo

Permite cadastrar um veículo alugado para um usuário, informando:

- Marca;
- Modelo;
- Ano.

### Listar veículos alugados

Exibe no terminal os veículos cadastrados no banco de dados.
