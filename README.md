## Executando Tarefas Automatizados com AWS Lambda e S3 (LocalStack)

Este projeto foi desenvolvido para consolidar conceitos de **automação de infraestrutura e processamento de dados serverless** utilizando **AWS Lambda**, **S3** e **DynamoDB** em ambiente **LocalStack**.
Ele simula um fluxo real de upload de notas fiscais, onde um arquivo JSON é enviado para o S3 e automaticamente processado por uma Lambda Function que grava os dados no DynamoDB.

---

## Arquitetura do Projeto

**Fluxo completo:**

1. O usuário faz upload de um arquivo JSON (`notas_fiscais_2025.json`) para o bucket S3 `notas-fiscais-upload`.
2.  O S3 dispara um **evento** que invoca a função **Lambda `ProcessarNotasFiscais`**.
3. A Lambda lê o arquivo do S3, processa os dados e insere cada nota na tabela **DynamoDB `NotasFiscais`**.
4. Os dados podem ser consultados diretamente no DynamoDB via CLI ou console LocalStack Desktop.

---

## Tecnologias Utilizadas

- **AWS Lambda (via LocalStack)**
- **Amazon S3**
- **Amazon DynamoDB**
- **AWS CLI**
- **Python 3.9**
- **LocalStack + Docker**
- **PowerShell**

---

## Estrutura do Projeto
PROJETO-AUTOMAÇÃO/
 - lambda_functions.py # Código principal da Lambda
 - lambda_functions.zip # Pacote zipado da Lambda
 - notas_fiscais_2025.json # Dados de teste
 - notification_roles.json # Configuração do trigger S3 -> Lambda
 - output.json # Saída da execução Lambda
referência
- evento.json # Teste do projeto
 - README.md # Este arquivo

## Objetivo do Desafio

Aplicar os conceitos de:
- Automação de infraestrutura na AWS;
- Integração entre serviços serverless (Lambda, S3 e DynamoDB);
- Criação de APIs com API Gateway;
- Uso de ferramentas locais (LocalStack e AWS CLI).

---
## 📸 Demonstração

### LocalStack em execução
![LocalStack Rodando](img/Running.png)

### Função Lambda criada
![Lambda Criada](img/Lambda.png)
![Lambda informação](img/Lambda-info.png)

### Upload no S3
![Upload no S3](img/Bucket.png)
![informação no S3](img/bucket-2.png)

### Dados inseridos no DynamoDB
![Registros DynamoDB localstack](img/TableDynamo-db.png)
![Registros DynamoDB inserido pelo prompt](img/Tables-DynamoDB.png)