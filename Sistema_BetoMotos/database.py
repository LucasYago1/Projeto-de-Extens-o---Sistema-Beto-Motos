import sqlite3

DB_NAME = "beto_motos.db"

def conectar_bd():
    """Estabelece a conexão com o banco SQLite e ativa suporte a chaves estrangeiras."""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def inicializar_banco():
    """Cria as tabelas no banco de dados se elas não existirem."""
    conn = conectar_bd()
    cursor = conn.cursor()
    
    # Tabela de Usuários
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Usuarios (
        ID_Usuario INTEGER PRIMARY KEY AUTOINCREMENT,
        Login TEXT UNIQUE NOT NULL,
        Senha TEXT NOT NULL
    )''')
    
    # Tabela de Fornecedores
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Fornecedores (
        ID_Fornecedor INTEGER PRIMARY KEY AUTOINCREMENT,
        Nome_Empresa TEXT NOT NULL,
        Telefone TEXT,
        Email TEXT
    )''')
    
    # Tabela de Peças
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Pecas (
        ID_Peca INTEGER PRIMARY KEY AUTOINCREMENT,
        Nome TEXT NOT NULL,
        Marca TEXT,
        Categoria TEXT,
        Quantidade_Atual INTEGER DEFAULT 0,
        Estoque_Minimo INTEGER DEFAULT 0,
        ID_Fornecedor INTEGER,
        FOREIGN KEY (ID_Fornecedor) REFERENCES Fornecedores(ID_Fornecedor)
    )''')
    
    # Tabela de Movimentações
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Movimentacoes (
        ID_Movimento INTEGER PRIMARY KEY AUTOINCREMENT,
        Tipo_Movimento TEXT NOT NULL,
        Quantidade INTEGER NOT NULL,
        Data TEXT NOT NULL,
        ID_Peca INTEGER,
        FOREIGN KEY (ID_Peca) REFERENCES Pecas(ID_Peca)
    )''')
    
    # Criar usuário admin padrão
    cursor.execute("SELECT COUNT(*) FROM Usuarios")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Usuarios (Login, Senha) VALUES (?, ?)", ("admin", "admin123"))
        
    conn.commit()
    conn.close()