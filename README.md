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

<!-- ADICIONE A IMAGEM DO MENU PRINCIPAL AQUI -->

<p align="center">
  <img src=""C:\Users\phrri\OneDrive\Imagens\Screenshots\Captura de tela 2026-12-31 181120.png" />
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
```

## ⚙️ Configuração e execução

### 1. Clone o repositório

```bash
git clone https://github.com/phzdev7/NexStock.git
```

### 2. Entre na pasta

```bash
cd NexStock
```

### 3. Crie o ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Configure o banco de dados

Execute o script `sql/database.sql` no MySQL.

Crie um arquivo `.env` na raiz do projeto:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha
DB_NAME=stockmanager_db
```

### 7. Execute o sistema

```bash
python main.py
```

## 🔐 Segurança

As credenciais do banco de dados são armazenadas em variáveis de ambiente utilizando `python-dotenv`.

O arquivo `.env` não deve ser enviado ao GitHub.

## 📚 Objetivos de desenvolvimento

- [x] Estrutura inicial do projeto.
- [x] Configuração da conexão com MySQL.
- [x] Modelo de produto.
- [x] Implementação inicial do cadastro de produtos.
- [ ] Consulta de produtos.
- [ ] Atualização de produtos.
- [ ] Exclusão de produtos.
- [ ] Integração completa com a interface gráfica.
- [ ] Controle de entradas e saídas.
- [ ] Dashboard com indicadores.
- [ ] Relatórios de estoque.

## 👨‍💻 Desenvolvedor

**Paulo Henrique**

Estudante de programação com interesse em desenvolvimento de software, Python, inteligência artificial e soluções tecnológicas.

<p>
  <a href="https://github.com/phzdev7">
    <img src="https://img.shields.io/badge/GitHub-phzdev7-181717?style=for-the-badge&logo=github" />
  </a>
</p>

---

<p align="center">
  Desenvolvido por Paulo Henrique | NexStock
</p>
