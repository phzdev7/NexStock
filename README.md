# 📦 NexStock

### Sistema Inteligente de Controle de Estoque

<p align="center">
  <strong>Organização, controle e gerenciamento de estoque em um só lugar.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql" />
  <img src="https://img.shields.io/badge/Interface-Tkinter-22C55E?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow?style=for-the-badge" />
</p>

---

## 🖥️ Preview

<p align="center">
  <img src="docs/img/nexstock-preview.png" width="850" alt="Interface principal do NexStock" />
</p>

## 📌 Sobre o projeto

O **NexStock** é um sistema desktop de controle de estoque desenvolvido em Python, com integração ao banco de dados MySQL e interface gráfica construída com Tkinter.

O objetivo é desenvolver uma solução prática para o gerenciamento de produtos, permitindo organizar informações, acompanhar quantidades e facilitar o controle de estoque.

O projeto também tem como propósito aplicar conceitos de programação orientada a objetos, arquitetura de software, integração com banco de dados e desenvolvimento de interfaces gráficas.

## 🚀 Funcionalidades

### Gerenciamento de produtos
- [x] Cadastro de produtos integrado ao MySQL.
- [x] Consulta de produtos no repositório.
- [x] Exclusão de produtos no repositório.
- [x] Integração inicial da interface com o banco de dados.
- [ ] Consulta de produtos pela interface.
- [ ] Edição de informações pela interface.

### Controle de estoque
- [ ] Gerenciamento de quantidades.
- [ ] Definição de estoque mínimo.
- [ ] Organização por categorias.
- [ ] Controle de preços de custo e venda.
- [ ] Registro de validade dos produtos.
- [ ] Controle de entradas e saídas.

*As funcionalidades serão implementadas gradualmente durante o desenvolvimento.*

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
├── docs/
│   └── images/
│       └── nexstock-preview.png
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
├── README.md
└── testar_conexao.py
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

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Git Bash:**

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

As credenciais de conexão com o banco de dados são armazenadas em variáveis de ambiente utilizando `python-dotenv`.

O arquivo `.env` está incluído no `.gitignore` e não deve ser enviado ao GitHub.

## 📚 Roadmap

- [x] Estrutura inicial do projeto.
- [x] Configuração da conexão com MySQL.
- [x] Modelo de produto.
- [x] Implementação do cadastro de produtos.
- [x] Integração inicial da interface com o banco de dados.
- [x] Consulta de produtos no repositório.
- [x] Exclusão de produtos no repositório.
- [ ] Consulta e exclusão integradas à interface.
- [ ] Atualização de produtos pela interface.
- [ ] Controle de entradas e saídas.
- [ ] Dashboard com indicadores.
- [ ] Relatórios de estoque.

## 👨‍💻 Desenvolvedor

**Paulo Henrique**

Estudante de programação interessado em desenvolvimento de software, Python, inteligência artificial e criação de soluções tecnológicas.

<p>
  <a href="https://github.com/phzdev7">
    <img src="https://img.shields.io/badge/GitHub-phzdev7-181717?style=for-the-badge&logo=github" />
  </a>
</p>
