"""
Script Python para gerenciar a Tabela Biblioteca do Baserow
Uso: python biblioteca.py [listar|adicionar|atualizar|deletar|disponiveis|por_categoria]
"""

import requests
import json
from typing import List, Dict, Optional
from datetime import datetime

# Configuração
BASEROW_BASE_URL = "https://api.baserow.io/api/database/rows"
DATABASE_ID = "385202"
TABLE_ID = "898818"
TOKEN = "SEU_TOKEN_AQUI"  # ⚠️ Substitua pelo seu token

# Headers para requisições
HEADERS = {
    "Authorization": f"Token {TOKEN}",
    "Content-Type": "application/json",
}

class BibliotecaAPI:
    """Classe para gerenciar a Biblioteca via API Baserow"""
    
    def __init__(self, token: str, table_id: str = TABLE_ID):
        self.base_url = f"{BASEROW_BASE_URL}/{table_id}/"
        self.headers = {
            "Authorization": f"Token {token}",
            "Content-Type": "application/json",
        }
    
    def listar_livros(self) -> List[Dict]:
        """Retorna todos os livros da biblioteca"""
        try:
            response = requests.get(self.base_url, headers=self.headers)
            response.raise_for_status()
            return response.json()["results"]
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao listar livros: {e}")
            return []
    
    def adicionar_livro(self, titulo: str, autor: str, isbn: str, 
                       data_publicacao: str, categoria: str, disponivel: bool = True) -> Optional[Dict]:
        """Adiciona um novo livro à biblioteca"""
        dados = {
            "Título": titulo,
            "Autor": autor,
            "ISBN": isbn,
            "Data de Publicação": data_publicacao,
            "Categoria": categoria,
            "Disponível": disponivel,
        }
        try:
            response = requests.post(self.base_url, json=dados, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao adicionar livro: {e}")
            return None
    
    def atualizar_livro(self, livro_id: int, **kwargs) -> Optional[Dict]:
        """Atualiza dados de um livro existente"""
        url = f"{self.base_url}{livro_id}/"
        try:
            response = requests.patch(url, json=kwargs, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao atualizar livro: {e}")
            return None
    
    def deletar_livro(self, livro_id: int) -> bool:
        """Deleta um livro da biblioteca"""
        url = f"{self.base_url}{livro_id}/"
        try:
            response = requests.delete(url, headers=self.headers)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao deletar livro: {e}")
            return False
    
    def livros_disponiveis(self) -> List[Dict]:
        """Retorna apenas livros disponíveis"""
        livros = self.listar_livros()
        return [l for l in livros if l.get("Disponível", False)]
    
    def livros_por_categoria(self, categoria: str) -> List[Dict]:
        """Retorna livros de uma categoria específica"""
        livros = self.listar_livros()
        return [l for l in livros if l.get("Categoria") == categoria]
    
    def exibir_livros(self, livros: List[Dict]):
        """Exibe livros em formato legível"""
        if not livros:
            print("📭 Nenhum livro encontrado.")
            return
        
        print(f"\n📚 Total de {len(livros)} livro(s):\n")
        for livro in livros:
            disponivel = "✅" if livro.get("Disponível") else "❌"
            print(f"{disponivel} {livro.get('Título', 'N/A')}")
            print(f"   Autor: {livro.get('Autor', 'N/A')}")
            print(f"   ISBN: {livro.get('ISBN', 'N/A')}")
            print(f"   Categoria: {livro.get('Categoria', 'N/A')}")
            print(f"   Data Publicação: {livro.get('Data de Publicação', 'N/A')}")
            print()


# ============================================================================
# EXEMPLOS DE USO
# ============================================================================

def exemplo_basico():
    """Exemplo básico de uso"""
    api = BibliotecaAPI(TOKEN)
    
    # Listar todos os livros
    print("📖 Listando todos os livros:\n")
    livros = api.listar_livros()
    api.exibir_livros(livros)


def exemplo_adicionar():
    """Exemplo: Adicionar novo livro"""
    api = BibliotecaAPI(TOKEN)
    
    novo_livro = api.adicionar_livro(
        titulo="O Cortiço",
        autor="Aluísio Azevedo",
        isbn="978-85-1111-111-1",
        data_publicacao="1890-03-15",
        categoria="Ficção",
        disponivel=True
    )
    
    if novo_livro:
        print("✅ Livro adicionado com sucesso!")
        print(f"ID: {novo_livro.get('id')}")
    else:
        print("❌ Falha ao adicionar livro")


def exemplo_filtinar():
    """Exemplo: Filtrar livros"""
    api = BibliotecaAPI(TOKEN)
    
    # Livros disponíveis
    print("✅ Livros disponíveis:\n")
    disponiveis = api.livros_disponiveis()
    api.exibir_livros(disponiveis)
    
    # Livros de ficção
    print("\n🎭 Livros de Ficção:\n")
    ficcao = api.livros_por_categoria("Ficção")
    api.exibir_livros(ficcao)


def exemplo_atualizar():
    """Exemplo: Atualizar disponibilidade"""
    api = BibliotecaAPI(TOKEN)
    
    # Marcar livro como indisponível
    resultado = api.atualizar_livro(1, Disponível=False)
    if resultado:
        print(f"✅ Livro ID 1 marcado como indisponível")
    else:
        print(f"❌ Erro ao atualizar livro")


def exemplo_estatisticas():
    """Exemplo: Estatísticas da biblioteca"""
    api = BibliotecaAPI(TOKEN)
    
    livros = api.listar_livros()
    disponiveis = api.livros_disponiveis()
    
    print("📊 ESTATÍSTICAS DA BIBLIOTECA")
    print(f"   Total de livros: {len(livros)}")
    print(f"   Disponíveis: {len(disponiveis)}")
    print(f"   Indisponíveis: {len(livros) - len(disponiveis)}")
    print(f"   Taxa de disponibilidade: {(len(disponiveis) / len(livros) * 100):.1f}%")
    
    # Distribuição por categoria
    categorias = {}
    for livro in livros:
        cat = livro.get("Categoria", "Sem categoria")
        categorias[cat] = categorias.get(cat, 0) + 1
    
    print("\n📂 Distribuição por categoria:")
    for categoria, quantidade in categorias.items():
        print(f"   {categoria}: {quantidade}")


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("📚 BIBLIOTECA BASEROW - Script de Gerenciamento")
    print("=" * 60)
    
    # Descomente a função que deseja executar:
    
    # exemplo_basico()          # Listar todos os livros
    # exemplo_adicionar()       # Adicionar novo livro
    # exemplo_filtinar()        # Filtrar livros
    # exemplo_atualizar()       # Atualizar livro
    exemplo_estatisticas()    # Ver estatísticas
    
    print("\n" + "=" * 60)
