# 🚀 Como publicar este projeto no GitHub

## 📋 Pré-requisitos

1. ✅ Conta no GitHub (crie em [github.com](https://github.com))
2. ✅ Git instalado no seu computador
3. ✅ Este repositório local com os arquivos README.md e BIBLIOTECA.md

---

## 🔧 Passo a Passo

### 1️⃣ Criar repositório no GitHub

1. Acesse [github.com/new](https://github.com/new)
2. Preencha:
   - **Repository name:** `baserow-api-docs` (ou outro nome)
   - **Description:** `Documentação da API Baserow - Tabela Biblioteca`
   - **Visibility:** `Public` (para compartilhar) ou `Private` (privado)
3. Clique em **Create repository**

### 2️⃣ Configurar Git localmente

Abra o PowerShell no diretório `d:\baserow` e execute:

```powershell
# Inicializar repositório git
git init

# Configurar usuário (se não tiver configurado)
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@example.com"

# Adicionar todos os arquivos
git add .

# Fazer primeiro commit
git commit -m "Adiciona documentação inicial da API Baserow"
```

### 3️⃣ Conectar ao repositório remoto

No GitHub, após criar o repositório, ele mostrará um comando como:

```powershell
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/baserow-api-docs.git
git push -u origin main
```

**Copie e execute cada linha** no PowerShell.

### 4️⃣ Fazer push (enviar para GitHub)

```powershell
git push origin main
```

Se pedirpara autenticação, use:
- **Username:** seu usuário do GitHub
- **Password:** seu token de acesso pessoal ([criar aqui](https://github.com/settings/tokens))

---

## 📁 Estrutura do Repositório

```
baserow-api-docs/
├── README.md          ← Documentação principal da API
├── BIBLIOTECA.md      ← Documentação específica da tabela
└── GITHUB.md          ← Este arquivo
```

---

## ✅ Próximos Commits

Após fazer alterações, use:

```powershell
# Ver arquivos modificados
git status

# Adicionar mudanças
git add .

# Fazer commit
git commit -m "Descrição das mudanças"

# Enviar para GitHub
git push origin main
```

### Exemplos de mensagens de commit

```
git commit -m "Adiciona exemplos com Python na documentação"
git commit -m "Corrige estrutura de campos da tabela Biblioteca"
git commit -m "Adiciona seção de troubleshooting"
git commit -m "Atualiza dados de exemplo dos livros"
```

---

## 🔒 Segurança - Proteger seu Token

**⚠️ IMPORTANTE:** Nunca commite seu token API no GitHub!

Se acidentalmente enviou um token:

1. Revogue o token no Baserow imediatamente
2. Gere um novo token
3. Use `git` para remover o commit (se necessário)

---

## 📊 Visualizar no GitHub

Após fazer push, seu repositório estará em:

```
https://github.com/SEU_USUARIO/baserow-api-docs
```

O GitHub renderizará automaticamente o `README.md` como página inicial do repositório.

---

## 🎯 Dicas para Manter Organizado

✅ Faça commits frequentes (a cada mudança lógica)  
✅ Use mensagens descritivas nos commits  
✅ Mantenha o README atualizado  
✅ Documente novos endpoints conforme criar  
✅ Use `.gitignore` para arquivos com tokens (se houver)

---

## 📚 Exemplo de .gitignore

Se quiser adicionar um arquivo `.gitignore`:

```
# Arquivos de configuração sensível
.env
tokens.txt
config.local.json

# Sistema operacional
.DS_Store
Thumbs.db

# IDEs
.vscode/
.idea/
*.swp
```

Adicione com:
```powershell
git add .gitignore
git commit -m "Adiciona .gitignore"
git push origin main
```

---

## 🔗 Recursos Úteis

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)

---

**Última atualização:** Março 2026
