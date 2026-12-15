# API de Finanças Pessoais

API REST para controle de gastos pessoais, desenvolvida em Python com FastAPI.

> 🚧 **Projeto em desenvolvimento.** Os dados ainda ficam em memória; a próxima etapa é a integração com banco de dados.

## Funcionalidades

- Cadastrar, listar, buscar, editar e apagar gastos (CRUD completo)
- Validação automática dos dados com Pydantic
- Bloqueio de valores negativos ou iguais a zero
- Respostas com os códigos HTTP corretos (200, 404, 422)
- Documentação interativa gerada automaticamente em `/docs`

## Tecnologias

- Python
- FastAPI
- Pydantic
- Uvicorn

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/gastos` | Lista todos os gastos |
| GET | `/gastos/{id}` | Busca um gasto pelo ID |
| POST | `/gastos` | Cadastra um gasto |
| PUT | `/gastos/{id}` | Edita um gasto |
| DELETE | `/gastos/{id}` | Apaga um gasto |

Exemplo de gasto:

```json
{
  "descricao": "Mercado",
  "valor": 50.90,
  "categoria": "Alimentação"
}
```

## Como rodar

```bash
# Criar e ativar o ambiente virtual (Windows)
python -m venv venv
venv\Scripts\activate

# Instalar as dependências
pip install -r requirements.txt

# Iniciar a API
uvicorn main:app --reload
```

Depois, acesse a documentação em `http://127.0.0.1:8000/docs`.

## Próximos passos

- [ ] Banco de dados com SQLite
- [ ] Organização do projeto em vários arquivos
- [ ] Cadastro de usuários e login
- [ ] Testes automatizados
- [ ] Front-end em JavaScript

## Autor

Nicollas Scarpelli Leon, estudante de Análise e Desenvolvimento de Sistemas.
