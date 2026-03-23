# 🚀 API - Projeto Baserow

## 📋 Descrição

Esta API fornece acesso completo aos dados de registros armazenados no Baserow. Você pode listar, criar, atualizar e deletar registros de suas tabelas através de endpoints RESTful.

---

## 📚 Banco de Dados e Tabelas

### 🏛️ Biblioteca (Database ID: 385202)

A tabela **Biblioteca** foi criada para gerenciar um acervo de livros com informações completas e disponibilidade.

#### 📋 Estrutura de Campos

| Campo | Tipo | Descrição |
|-------|------|-----------|
| **Título** | Texto | Nome do livro (campo principal) |
| **Autor** | Texto | Nome do autor |
| **ISBN** | Texto | Código ISBN do livro |
| **Data de Publicação** | Data | Quando o livro foi publicado |
| **Categoria** | Select | Ficção, Não-Ficção, Ciência, História |
| **Disponível** | Boolean | Se o livro está disponível (✅ Sim / ❌ Não) |

#### 📖 Dados de Exemplo

A tabela contém 5 registros iniciais:

1. **Dom Casmurro**
   - Autor: Machado de Assis
   - ISBN: 978-85-7206-123-4
   - Data: 01/01/1899
   - Categoria: Ficção
   - Status: ✅ Disponível

2. **A Revolução dos Bichos**
   - Autor: George Orwell
   - ISBN: 978-85-1234-567-0
   - Data: 17/08/1945
   - Categoria: Ficção
   - Status: ❌ Não disponível

3. **O Pequeno Príncipe**
   - Autor: Antoine de Saint-Exupéry
   - ISBN: 978-85-5678-901-2
   - Data: 06/04/1943
   - Categoria: Ficção
   - Status: ✅ Disponível

4. **Sapiens: Uma Breve História da Humanidade**
   - Autor: Yuval Noah Harari
   - ISBN: 978-85-8765-432-1
   - Data: 04/09/2014
   - Categoria: História
   - Status: ✅ Disponível

5. **Uma Breve História da Física**
   - Autor: Leonard Susskind
   - ISBN: 978-85-3456-789-3
   - Data: 15/03/2020
   - Categoria: Ciência
   - Status: ❌ Não disponível

---

## 🌐 Base URL

```
https://api.baserow.io/api/database/rows/table_id/
```

> Substitua `table_id` pelo ID da sua tabela no Baserow

---

## 🔐 Autenticação

Todas as requisições requerem um token de autenticação no header:

```
Authorization: Token SEU_TOKEN
```

**Como obter seu token:**
1. Acesse [app.baserow.io](https://app.baserow.io)
2. Vá em Configurações do Usuário
3. Gere um novo token API
4. Copie e use nas suas requisições

---

## 📌 Endpoints

### 🔹 Listar todos os registros

**Método:** `GET`  
**Endpoint:** `/table_id/`

**Request:**
```bash
curl -X GET "https://api.baserow.io/api/database/rows/table_id/" \
  -H "Authorization: Token SEU_TOKEN"
```

**Response (exemplo):**
```json
{
  "count": 2,
  "results": [
    {
      "id": 1,
      "order": "1.00000000000000000000",
      "Nome": "João",
      "Idade": 25
    },
    {
      "id": 2,
      "order": "2.00000000000000000000",
      "Nome": "Maria",
      "Idade": 30
    }
  ]
}
```

---

### 🔹 Criar novo registro

**Método:** `POST`  
**Endpoint:** `/table_id/`

**Request:**
```bash
curl -X POST "https://api.baserow.io/api/database/rows/table_id/" \
  -H "Authorization: Token SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "Nome": "João",
    "Idade": 25
  }'
```

**Body (exemplo):**
```json
{
  "Nome": "João",
  "Idade": 25
}
```

**Response:**
```json
{
  "id": 3,
  "order": "3.00000000000000000000",
  "Nome": "João",
  "Idade": 25
}
```

---

### 🔹 Atualizar registro

**Método:** `PATCH`  
**Endpoint:** `/table_id/{row_id}/`

**Request:**
```bash
curl -X PATCH "https://api.baserow.io/api/database/rows/table_id/1/" \
  -H "Authorization: Token SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "Idade": 26
  }'
```

**Body (exemplo):**
```json
{
  "Idade": 26
}
```

**Response:**
```json
{
  "id": 1,
  "order": "1.00000000000000000000",
  "Nome": "João",
  "Idade": 26
}
```

---

### 🔹 Deletar registro

**Método:** `DELETE`  
**Endpoint:** `/table_id/{row_id}/`

**Request:**
```bash
curl -X DELETE "https://api.baserow.io/api/database/rows/table_id/1/" \
  -H "Authorization: Token SEU_TOKEN"
```

**Response:**
```json
{}
```
(Retorna status 204 No Content)

---

## 📊 Tecnologias Utilizadas

- **API REST:** Baserow API
- **Autenticação:** Token Bearer
- **Formato:** JSON
- **Protocolo:** HTTPS

---

## 💾 Como Usar

### 1. Configurar autenticação

Copie seu token API do Baserow e use em todas as requisições.

### 2. Fazer requisições

Use qualquer cliente HTTP como `curl`, Postman, ou bibliotecas como `requests` (Python).

### 3. Exemplos com Python

```python
import requests

# Configurar
BASE_URL = "https://api.baserow.io/api/database/rows/table_id/"
TOKEN = "seu_token_aqui"
headers = {"Authorization": f"Token {TOKEN}"}

# Listar
response = requests.get(BASE_URL, headers=headers)
print(response.json())

# Criar
data = {"Nome": "João", "Idade": 25}
response = requests.post(BASE_URL, json=data, headers=headers)
print(response.json())

# Atualizar
response = requests.patch(f"{BASE_URL}1/", json={"Idade": 26}, headers=headers)
print(response.json())

# Deletar
response = requests.delete(f"{BASE_URL}1/", headers=headers)
print(response.status_code)
```

### 4. 📖 Exemplo Prático: Tabela Biblioteca

```python
import requests

# Configuração
BIBLIOTECA_URL = "https://api.baserow.io/api/database/rows/898818/"  # ID da tabela Biblioteca
TOKEN = "seu_token_aqui"
headers = {"Authorization": f"Token {TOKEN}"}

# Listar todos os livros
print("📚 Listando todos os livros:")
response = requests.get(BIBLIOTECA_URL, headers=headers)
livros = response.json()['results']
for livro in livros:
    print(f"- {livro['Título']} by {livro['Autor']} ({livro['Categoria']})")

# Adicionar um novo livro
print("\n➕ Adicionando novo livro:")
novo_livro = {
    "Título": "O Cortiço",
    "Autor": "Aluísio Azevedo",
    "ISBN": "978-85-1111-111-1",
    "Data de Publicação": "1890-03-15",
    "Categoria": "Ficção",
    "Disponível": True
}
response = requests.post(BIBLIOTECA_URL, json=novo_livro, headers=headers)
print(f"✅ Livro adicionado! ID: {response.json()['id']}")

# Listar apenas livros disponíveis
print("\n✅ Livros disponíveis:")
response = requests.get(BIBLIOTECA_URL, headers=headers)
livros_disponiveis = [l for l in response.json()['results'] if l['Disponível']]
for livro in livros_disponiveis:
    print(f"- {livro['Título']} ({livro['Categoria']})")
```

---

## ⚠️ Código de Status HTTP

| Código | Significado |
|--------|------------|
| 200 | ✅ OK - Requisição bem-sucedida |
| 201 | ✅ Created - Registro criado |
| 204 | ✅ No Content - Deletado com sucesso |
| 400 | ❌ Bad Request - Dados inválidos |
| 401 | ❌ Unauthorized - Token inválido |
| 404 | ❌ Not Found - Registro não encontrado |
| 500 | ❌ Server Error - Erro no servidor |

---

## � Dicas para Trabalhar com a Biblioteca

### Filtrar Livros por Categoria

```python
# Buscar apenas livros de Ficção
response = requests.get(
    BIBLIOTECA_URL,
    params={"Categoria": "Ficção"},
    headers=headers
)
```

### Verificar Disponibilidade

```python
# Atualizar disponibilidade de um livro
livro_id = 1
requests.patch(
    f"{BIBLIOTECA_URL}{livro_id}/",
    json={"Disponível": False},  # Marcar como indisponível
    headers=headers
)
```

### Ordenar por Data de Publicação

```python
# Livros mais recentes primeiro
response = requests.get(
    BIBLIOTECA_URL,
    params={"order_by": "-Data de Publicação"},
    headers=headers
)
```

---

## �🛠️ Troubleshooting

**Token expirado?**
- Gere um novo token no Baserow

**Erro 400 Bad Request?**
- Verifique o formato do JSON
- Confirme que os nomes dos campos estão corretos

**Erro 404 Not Found?**
- Verifique se o `table_id` está correto
- Verifique se o `row_id` existe

---

## ✅ Status da Biblioteca

| Item | Status | Detalhes |
|------|--------|----------|
| **Banco de Dados** | ✅ Criado | ID: 385202 |
| **Tabela Biblioteca** | ✅ Criada | ID da tabela: 898818 |
| **Estrutura** | ✅ Completa | 6 campos configurados |
| **Dados de Exemplo** | ✅ Inseridos | 5 livros prontos para usar |
| **Disponibilidade** | ✅ Pronta | Tabela em produção |

A tabela está **100% operacional** e pronta para gerenciar seu acervo de biblioteca!

---

## 📚 Documentação Oficial

Para mais informações, visite: [Baserow API Docs](https://baserow.io/docs/apis%2Fdatabase%2Frows)

---

**Última atualização:** Março 2026
