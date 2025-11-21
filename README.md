📍 Consulta de Endereço via CEP
Este é um projeto simples em Python que realiza a consulta de informações de endereço (Logradouro, Bairro, Localidade, UF, etc.) a partir de um CEP informado pelo usuário. O script utiliza a API pública do ViaCEP e também calcula o tempo de execução da requisição.

🚀 Funcionalidades
Validação simples de entrada: Verifica se o CEP informado possui 8 dígitos.

Consulta à API: Busca os dados do endereço em tempo real via requisição HTTP.

Exibição Detalhada: Mostra informações completas como Logradouro, Bairro, Cidade, Estado, Região e DDD (se disponível no retorno).

Métrica de Performance: Exibe o tempo exato que a requisição levou para ser processada.

🛠️ Tecnologias Utilizadas
Python 3 - Linguagem principal.

Requests - Biblioteca para fazer requisições HTTP.

Time - Módulo nativo para manipulação de tempo e medição de performance.

ViaCEP API - Webservice gratuito para consulta de códigos postais do Brasil.

📋 Pré-requisitos
Antes de começar, você precisará ter o Python instalado em sua máquina. Além disso, é necessário instalar a biblioteca externa requests.

🔧 Instalação
Clone este repositório:

Bash

git clone https://seu-repositorio-aqui.git
Instale as dependências necessárias:

Bash

pip install requests
💻 Como usar
Execute o script no seu terminal:

Bash

python nome_do_seu_arquivo.py
Quando solicitado, digite o CEP desejado (apenas números, sem traços ou pontos):

Plaintext

Informe o CEP: 01001000
📄 Exemplo de Saída
Após inserir um CEP válido, o programa retornará algo semelhante a:

Plaintext

CEP: 01001-000
Logradouro: Praça da Sé
Complemento: lado ímpar
Bairro: Sé
Localidade: São Paulo
UF: SP
Estado: São Paulo
Região: Sudeste
Tempo de execução: 0.12534213066101074
⚠️ Observações
Certifique-se de digitar o CEP apenas com números (8 dígitos).

O script requer conexão com a internet para acessar a API do ViaCEP.