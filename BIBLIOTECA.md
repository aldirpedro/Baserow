# 📚 Documentação da Tabela Biblioteca

## 📌 Informações Gerais

| Propriedade | Valor |
|-----------|-------|
| **Banco de Dados ID** | 385202 |
| **Tabela ID** | 898818 |
| **Nome da Tabela** | Biblioteca |
| **Status** | ✅ Ativa e Operacional |
| **Criada em** | Março 2026 |
| **Total de Registros** | 5 (dados de exemplo) |

---

## 🏗️ Estrutura da Tabela

### Campos Configurados

```
┌─────────────────────────────────────────────────────┐
│ BIBLIOTECA - Estrutura de Campos                    │
├─────────────────────────────────────────────────────┤
│ 1. Título (Texto) - CAMPO PRINCIPAL                 │
│ 2. Autor (Texto)                                    │
│ 3. ISBN (Texto)                                     │
│ 4. Data de Publicação (Data)                        │
│ 5. Categoria (Select)                               │
│    └─ Opções: Ficção, Não-Ficção, Ciência, História│
│ 6. Disponível (Boolean)                             │
│    └─ true: Disponível | false: Não Disponível     │
└─────────────────────────────────────────────────────┘
```

---

## 📖 Registros de Exemplo

### 1️⃣ Dom Casmurro

```json
{
  "id": 1,
  "Título": "Dom Casmurro",
  "Autor": "Machado de Assis",
  "ISBN": "978-85-7206-123-4",
  "Data de Publicação": "1899-01-01",
  "Categoria": "Ficção",
  "Disponível": true
}
```

**Características:**
- 📅 Publicado em 1899
- 🎭 Clássico da literatura brasileira
- ✅ Disponível para empréstimo

---

### 2️⃣ A Revolução dos Bichos

```json
{
  "id": 2,
  "Título": "A Revolução dos Bichos",
  "Autor": "George Orwell",
  "ISBN": "978-85-1234-567-0",
  "Data de Publicação": "1945-08-17",
  "Categoria": "Ficção",
  "Disponível": false
}
```

**Características:**
- 📅 Publicado em 1945
- 🔖 Distopia e sátira política
- ❌ Indisponível (emprestado)

---

### 3️⃣ O Pequeno Príncipe

```json
{
  "id": 3,
  "Título": "O Pequeno Príncipe",
  "Autor": "Antoine de Saint-Exupéry",
  "ISBN": "978-85-5678-901-2",
  "Data de Publicação": "1943-04-06",
  "Categoria": "Ficção",
  "Disponível": true
}
```

**Características:**
- 📅 Publicado em 1943
- ✨ Obra de fantasia e filosofia
- ✅ Disponível para empréstimo

---

### 4️⃣ Sapiens: Uma Breve História da Humanidade

```json
{
  "id": 4,
  "Título": "Sapiens: Uma Breve História da Humanidade",
  "Autor": "Yuval Noah Harari",
  "ISBN": "978-85-8765-432-1",
  "Data de Publicação": "2014-09-04",
  "Categoria": "História",
  "Disponível": true
}
```

**Características:**
- 📅 Publicado em 2014
- 📚 Ensaio histórico e antropológico
- ✅ Disponível para empréstimo

---

### 5️⃣ Uma Breve História da Física

```json
{
  "id": 5,
  "Título": "Uma Breve História da Física",
  "Autor": "Leonard Susskind",
  "ISBN": "978-85-3456-789-3",
  "Data de Publicação": "2020-03-15",
  "Categoria": "Ciência",
  "Disponível": false
}
```

**Características:**
- 📅 Publicado em 2020
- 🔬 Divulgação científica
- ❌ Indisponível (emprestado)

---

## 📊 Resumo dos Dados

### Distribuição por Categoria

| Categoria | Quantidade | Exemplos |
|-----------|-----------|----------|
| **Ficção** | 3 | Dom Casmurro, A Revolução dos Bichos, O Pequeno Príncipe |
| **História** | 1 | Sapiens |
| **Ciência** | 1 | Uma Breve História da Física |
| **Não-Ficção** | 0 | - |

### Distribuição de Disponibilidade

| Status | Quantidade | Percentual |
|--------|-----------|-----------|
| ✅ Disponível | 3 | 60% |
| ❌ Indisponível | 2 | 40% |

### Distribuição Temporal

| Período | Quantidade |
|---------|-----------|
| Século XIX (1800-1899) | 1 |
| Século XX (1900-1999) | 3 |
| Século XXI (2000-2026) | 1 |

---

## 🔗 Acesso via API

### Base URL para Biblioteca

```
https://api.baserow.io/api/database/rows/898818/
```

### Exemplos de Requisições

**Listar todos os livros:**
```bash
curl -X GET "https://api.baserow.io/api/database/rows/898818/" \
  -H "Authorization: Token SEU_TOKEN"
```

**Adicionar novo livro:**
```bash
curl -X POST "https://api.baserow.io/api/database/rows/898818/" \
  -H "Authorization: Token SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "Título": "O Cortiço",
    "Autor": "Aluísio Azevedo",
    "ISBN": "978-85-1111-111-1",
    "Data de Publicação": "1890-03-15",
    "Categoria": "Ficção",
    "Disponível": true
  }'
```

**Atualizar disponibilidade:**
```bash
curl -X PATCH "https://api.baserow.io/api/database/rows/898818/1/" \
  -H "Authorization: Token SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"Disponível": false}'
```

---

## 💾 Próximos Passos

- ✅ Tabela criada e estruturada
- ✅ Dados de exemplo inseridos
- ⏳ Integração com aplicações
- ⏳ Gerenciamento de empréstimos (funcionalidade futura)
- ⏳ Relatórios e estatísticas

---

## 📞 Suporte

Para dúvidas sobre a API do Baserow, consulte:
- [Documentação Oficial](https://baserow.io/docs/apis%2Fdatabase%2Frows)
- [Comunidade Baserow](https://community.baserow.io/)

**Última atualização:** Março 2026
