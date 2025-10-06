
import json

dados = {
    "records": [
        {"id": "NF-001", "cliente": "Joao Silva", "valor": 1500.50, "data_emissao": "2025-01-15"},
        {"id": "NF-002", "cliente": "Maria Oliveira", "valor": 2300.00, "data_emissao": "2025-01-20"},
        {"id": "NF-003", "cliente": "Carlos Pereira", "valor": 980.75, "data_emissao": "2025-01-25"}
    ]
}

with open("notas_fiscais_2025.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)

print("Arquivo notas_fiscais_2025.json criado com sucesso!")
