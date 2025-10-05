import pandas as pd
import sqlite3

# Lê a planilha Excel
df = pd.read_excel("veiculos.xlsx")

# Conecta ao banco
conn = sqlite3.connect("veiculos.db")
cursor = conn.cursor()

for _, row in df.iterrows():
    # Inserir ou atualizar veículo
    cursor.execute("""
        INSERT INTO veiculos (nome, tipo, eixos, placa, capacidade_kg, capacidade_litros, num_bocas, marca_tipo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(placa) DO UPDATE SET
            nome=excluded.nome,
            tipo=excluded.tipo,
            eixos=excluded.eixos,
            capacidade_kg=excluded.capacidade_kg,
            capacidade_litros=excluded.capacidade_litros,
            num_bocas=excluded.num_bocas,
            marca_tipo=excluded.marca_tipo,
            updated_at=CURRENT_TIMESTAMP
    """, (
        row["VEÍCULO"], row["Tipo"], row["Eixos"], row["PLACA"], row["CAP"],
        row["CAP_LITROS"] if "CAP_LITROS" in row else 0,
        row["N° Bocas"] if "N° Bocas" in row else 0,
        row["Marca / Tipo"]
    ))

    # Limpa compartimentos antigos
    cursor.execute("""
        DELETE FROM veiculos_compartimentos WHERE veiculo_id = (
            SELECT id FROM veiculos WHERE placa = ?
        )
    """, (row["PLACA"],))

    # Inserir compartimentos dinamicamente
    veiculo_id = cursor.execute("SELECT id FROM veiculos WHERE placa = ?", (row["PLACA"],)).fetchone()[0]
    for i in range(1, 7):  # até 6 compartimentos
        col_name = f"{i}° Compartimento"
        capacidade = row.get(col_name, 0)
        if pd.notna(capacidade) and capacidade > 0:
            cursor.execute("""
                INSERT INTO veiculos_compartimentos (veiculo_id, numero_compartimento, capacidade)
                VALUES (?, ?, ?)
            """, (veiculo_id, i, capacidade))

conn.commit()
conn.close()
print("✅ Veículos importados com sucesso e compartimentos atualizados!")
