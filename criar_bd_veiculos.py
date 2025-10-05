import sqlite3
from datetime import datetime

# Conecta ao banco
conn = sqlite3.connect("veiculos.db")
cursor = conn.cursor()

# Cria tabela principal de veículos
cursor.execute("""
CREATE TABLE IF NOT EXISTS veiculos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    tipo TEXT NOT NULL,
    eixos INTEGER,
    placa TEXT UNIQUE,
    capacidade_kg REAL,
    capacidade_litros REAL,
    num_bocas INTEGER,
    marca_tipo TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Cria tabela de compartimentos
cursor.execute("""
CREATE TABLE IF NOT EXISTS veiculos_compartimentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    veiculo_id INTEGER NOT NULL,
    numero_compartimento INTEGER NOT NULL,
    capacidade REAL DEFAULT 0,
    FOREIGN KEY (veiculo_id) REFERENCES veiculos(id) ON DELETE CASCADE
)
""")

# Insere alguns veículos de exemplo
veiculos_exemplo = [
    ("Truck 101", "truck", 2, "AAA1234", 12000, 8000, 4, "Marca A"),
    ("Bitrem 202", "bitrem", 5, "BBB5678", 32000, 25000, 8, "Marca B"),
    ("Carreta Frigorífica", "carreta", 3, "CCC9012", 28000, 20000, 6, "Marca C")
]

for v in veiculos_exemplo:
    cursor.execute("""
        INSERT OR IGNORE INTO veiculos (nome, tipo, eixos, placa, capacidade_kg, capacidade_litros, num_bocas, marca_tipo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, v)

conn.commit()
conn.close()
print("✅ Banco de dados criado com sucesso e veículos de exemplo adicionados!")
