(português - Brasil)
🚚 Projeto 363 – Roteirizador Inteligente
Este projeto implementa um roteirizador inteligente para otimização de rotas de transporte, com frontend em HTML/CSS/JS, backend em Flask, integração com banco de dados SQLite e cálculo de rotas via OpenRouteService (ORS).

📦 Pré-requisitos
Antes de rodar, instale:

Python 3.9+

pip (gerenciador de pacotes)

SQLite (já vem embutido no Python)

Dependências Python:

bash
pip install flask flask_sqlalchemy flask_security geopy requests openrouteservice pandas
⚙️ Configuração inicial
Clonar ou copiar os arquivos do projeto para uma pasta local.

Criar o banco de veículos:

bash
python criar_bd_veiculos.py
Isso gera o arquivo veiculos.db com alguns veículos de exemplo.

(Opcional) Importar veículos de uma planilha Excel:

Crie um arquivo veiculos.xlsx com colunas como VEÍCULO, Tipo, Eixos, PLACA, CAP, CAP_LITROS, N° Bocas, Marca / Tipo, 1° Compartimento, etc.

Execute:

bash
python Importar_veiculos.py
Configurar chave da API ORS:

Crie uma conta gratuita em OpenRouteService.

Obtenha sua chave de API.

No terminal, defina a variável de ambiente:

bash
export ORS_API_KEY="sua_chave_aqui"
(No Windows PowerShell: setx ORS_API_KEY "sua_chave_aqui")

🚀 Executando o servidor
Inicie o backend Flask:

bash
python main.py
O servidor rodará em:

Código
http://127.0.0.1:5000
Login inicial:

Usuário: admin@admin.com

Senha: 1234

🖥️ Uso do sistema
Faça login no navegador.

Preencha o peso da carga e adicione endereços (Origem + Paradas).

O sistema valida CEPs automaticamente via ViaCEP.

Selecione um veículo cadastrado.

Clique em Calcular Rota.

O sistema verifica se a carga cabe no veículo.

Geocodifica os endereços via Nominatim.

Calcula a rota via ORS.

Exibe no mapa com Leaflet.

Mostra resumo da distância total e lista de paradas.

📂 Estrutura de arquivos
index.html / overlay.css / style.css / script.js / formulario.html → Frontend

aco.py → Algoritmo de otimização por colônia de formigas (alternativo ao ORS)

rotas.py → Integração com ORS

main.py → Backend Flask + autenticação

criar_bd_veiculos.py → Criação do banco SQLite

Importar_veiculos.py → Importação de veículos via Excel

✅ Observações
O projeto usa Flask-Security para autenticação básica.

O cálculo de rota padrão é via ORS. O aco.py pode ser usado para testes offline.

O banco de veículos (veiculos.db) deve estar na mesma pasta que main.py.
========================================================================================================
(English - Britanic)
🚚 Project 363 – Intelligent Route Optimizer
This project implements an intelligent route planner for logistics and transport. It combines a modern frontend (HTML/CSS/JS), a Flask backend, a SQLite database for vehicles, and route calculation via OpenRouteService (ORS).

📦 Requirements
Before running, make sure you have:

Python 3.9+

pip (Python package manager)

SQLite (comes built-in with Python)

Install dependencies:

bash
pip install flask flask_sqlalchemy flask_security geopy requests openrouteservice pandas
⚙️ Setup
Clone or copy the project files into a local folder.

Create the vehicle database:

bash
python criar_bd_veiculos.py
This generates veiculos.db with sample vehicles.

(Optional) Import vehicles from Excel:

Prepare a file veiculos.xlsx with columns like VEÍCULO, Tipo, Eixos, PLACA, CAP, CAP_LITROS, N° Bocas, Marca / Tipo, 1° Compartimento, etc.

Run:

bash
python Importar_veiculos.py
Configure ORS API key:

Sign up at OpenRouteService to get a free API key.

Set the environment variable:

bash
export ORS_API_KEY="your_api_key_here"
(Windows PowerShell: setx ORS_API_KEY "your_api_key_here")

🚀 Running the Server
Start the Flask backend:

bash
python main.py
Open your browser at:

Código
http://127.0.0.1:5000
Login credentials (default admin):

Email: admin@admin.com

Password: 1234

🖥️ How to Use
Log in with the admin account.

Enter the cargo weight and add addresses (Origin + Stops).

CEP (postal code) validation is automatic via ViaCEP API.

Select a registered vehicle.

Click Calculate Route:

The system checks if the cargo fits the vehicle capacity.

Geocodes addresses via Nominatim.

Calculates the route via ORS.

Displays the route on the map using Leaflet.

Shows total distance and stop summary.

📂 Project Structure
index.html, overlay.css, style.css, script.js, formulario.html → Frontend

aco.py → Ant Colony Optimization algorithm (offline alternative to ORS)

rotas.py → ORS integration

main.py → Flask backend + authentication

criar_bd_veiculos.py → SQLite database creation

Importar_veiculos.py → Import vehicles from Excel

✅ Notes
Uses Flask-Security for basic authentication.

Default route calculation is via ORS. aco.py can be used for testing without ORS.

Vehicle database (veiculos.db) must be in the same folder as main.py.