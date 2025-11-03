# 🏫 Flask School API

API RESTful desenvolvida em **Flask** para o gerenciamento de **Professores**, **Turmas** e **Alunos**, estruturada em **MVC** (Model–View–Controller), com **SQLAlchemy**, **Swagger** para documentação e **Docker** para conteinerização.

---

## 🚀 Tecnologias Utilizadas

* **Python 3.11**
* **Flask 3.x**
* **Flask-SQLAlchemy**
* **Flask-Migrate (Alembic)**
* **Flasgger (Swagger UI)**
* **SQLite**
* **Docker / Docker Compose**

---

## 🧱 Estrutura do Projeto

```
flask-school-api/
├── app/
│   ├── __init__.py          # Inicialização do app Flask
│   ├── config.py            # Configuração do banco e ambiente
│   ├── extensions.py        # Extensões (db, migrate, etc.)
│   ├── models/              # Camada de Modelos (ORM)
│   │   ├── aluno.py
│   │   ├── professor.py
│   │   └── turma.py
│   ├── controllers/         # Camada de Controle (Rotas / Endpoints)
│   │   ├── aluno_controller.py
│   │   ├── professor_controller.py
│   │   └── turma_controller.py
│   ├── services/            # (Opcional) Camada de regras de negócio
│   └── utils/               # Funções auxiliares
│
├── migrations/              # Scripts de migração do banco (Alembic)
├── run.py                   # Ponto de entrada da aplicação
├── requirements.txt         # Dependências do projeto
├── Dockerfile               # Dockerfile da aplicação
├── docker-compose.yml       # Configuração Docker Compose
└── README.md
```

---

## ⚙️ Instalação e Execução Local

1. **Clone o repositório**

   ```bash
   git clone https://github.com/seu-usuario/flask-school-api.git
   cd flask-school-api
   ```

2. **Crie o ambiente virtual**

   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # ou
   source venv/bin/activate  # Linux/Mac
   ```

3. **Instale as dependências**

   ```bash
   pip install -r requirements.txt
   ```

4. **Inicialize o banco de dados**

   ```bash
   flask --app run.py db init
   flask --app run.py db migrate -m "create tables"
   flask --app run.py db upgrade
   ```

5. **Execute a API**

   ```bash
   flask run
   ```

A API estará disponível em:
📍 **[http://localhost:5000](http://localhost:5000)**

E a documentação Swagger em:
📘 **[http://localhost:5000/apidocs/](http://localhost:5000/apidocs/)**

---

## 🐳 Execução via Docker

### Build da imagem:

```bash
docker build -t flask-school-api .
```

### Executar o container:

```bash
docker run -d -p 5000:5000 --name flask-school flask-school-api
```

Ou, usando **docker-compose**:

```bash
docker compose up --build
```

Depois acesse:
📘 **[http://localhost:5000/apidocs/](http://localhost:5000/apidocs/)**

---

## 📘 Endpoints Principais

### Professores

| Método   | Rota                    | Descrição                  |
| -------- | ----------------------- | -------------------------- |
| `POST`   | `/api/professores/`     | Cria um novo professor     |
| `GET`    | `/api/professores/`     | Lista todos os professores |
| `GET`    | `/api/professores/{id}` | Busca um professor por ID  |
| `PUT`    | `/api/professores/{id}` | Atualiza um professor      |
| `DELETE` | `/api/professores/{id}` | Remove um professor        |

### Turmas

| Método   | Rota               | Descrição              |
| -------- | ------------------ | ---------------------- |
| `POST`   | `/api/turmas/`     | Cria uma nova turma    |
| `GET`    | `/api/turmas/`     | Lista todas as turmas  |
| `GET`    | `/api/turmas/{id}` | Busca uma turma por ID |
| `PUT`    | `/api/turmas/{id}` | Atualiza uma turma     |
| `DELETE` | `/api/turmas/{id}` | Remove uma turma       |

### Alunos

| Método   | Rota               | Descrição                           |
| -------- | ------------------ | ----------------------------------- |
| `POST`   | `/api/alunos/`     | Cria um novo aluno                  |
| `GET`    | `/api/alunos/`     | Lista todos os alunos               |
| `GET`    | `/api/alunos/{id}` | Busca um aluno por ID               |
| `PUT`    | `/api/alunos/{id}` | Atualiza um aluno e recalcula média |
| `DELETE` | `/api/alunos/{id}` | Remove um aluno                     |

---

## 🧠 Lógica de Negócio

* **Professor** possui **N turmas**.
* **Turma** pertence a **1 professor** e possui **N alunos**.
* **Aluno** pertence a **1 turma**.
* A **média final** do aluno é calculada automaticamente a partir das notas de 1º e 2º semestre.

---

## 🧑‍💻 Contribuição

1. Crie uma branch para sua feature:

   ```bash
   git checkout -b feature/nome-da-feature
   ```
2. Faça commits descritivos:

   ```bash
   git commit -m "feat: adiciona endpoint de listagem de turmas"
   ```
3. Envie seu código:

   ```bash
   git push origin feature/nome-da-feature
   ```
4. Abra um Pull Request no GitHub.

---

## 🧾 Licença

Projeto desenvolvido para fins educacionais —
livre para uso e modificação conforme necessidade acadêmica.
