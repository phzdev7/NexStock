# 📦 NexStock
### Sistema Inteligente de Controle de Estoque

<p align="center">
  <strong>Organização, controle e gerenciamento de estoque em um só lugar.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Interface-Tkinter-22C55E?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow?style=for-the-badge" />
</p>

---

## 🖥️ Preview

<p align="center">
  <img src="assets/preview.png" alt="Preview do sistema NexStock" width="800" />
</p>

---

## 📌 Sobre o projeto

O **NexStock** é um sistema desktop de controle de estoque desenvolvido em Python, com integração ao banco de dados MySQL e interface gráfica construída com Tkinter.

O projeto tem como objetivo oferecer uma solução organizada para o gerenciamento de produtos, permitindo controlar informações essenciais de estoque de maneira simples e eficiente.

Desenvolvido como projeto prático de aprendizado em desenvolvimento de software, programação orientada a objetos e integração com bancos de dados.

## 🚀 Funcionalidades

### Gerenciamento de produtos
- Cadastro de produtos.
- Consulta de produtos.
- Edição de informações.
- Exclusão de produtos.

### Controle de estoque
- Gerenciamento de quantidades.
- Definição de estoque mínimo.
- Organização por categorias.
- Controle de preços de custo e venda.
- Registro de validade dos produtos.

*Funcionalidades planejadas ou em desenvolvimento serão implementadas gradualmente.*

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| MySQL | Banco de dados relacional |
| Tkinter | Interface gráfica |
| MySQL Connector | Comunicação com o banco |
| Python Dotenv | Gerenciamento de variáveis de ambiente |
| Git e GitHub | Versionamento e documentação |

## 🏗️ Arquitetura do projeto

```text
NexStock/
│
├── assets/
│   └── preview.png
│
├── database/
│   └── connection.py
│
├── models/
│   └── produto.py
│
├── repositories/
│   └── produto_repository.py
│
├── services/
│
├── views/
│   └── janela.py
│
├── sql/
│   └── database.sql
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
├── testar_conexao.py
└── README.md
