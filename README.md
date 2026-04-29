 ETL com IA Generativa — Santander Dev Week 2023

Pipeline ETL em Python que gera mensagens de marketing personalizadas para clientes bancários usando IA generativa local.

 Sobre o Projeto

Desafio da Santander Dev Week 2023 adaptado para uso de IA 100% local e gratuita, seguindo o fluxo ETL completo sem depender de APIs pagas.

 Fluxo ETL

Extract

Leitura da base de clientes a partir de arquivo CSV com Pandas.

Transform

Geração de mensagens personalizadas sobre investimentos usando Ollama com modelo Llama 3.2 rodando localmente.

Load

Persistência dos dados enriquecidos em arquivo JSON local.

Como Executar

Pré-requisitos





Python 3.x



Ollama instalado

Instalação

Clone o repositório

git clone https://github.com/seu-usuario/etl-santander.git cd etl-santander

Instale as dependências

pip install pandas

Instale o Ollama e baixe o modelo

curl -fsSL https://ollama.com/install.sh | sh ollama pull llama3.2

Execute

python etl.py

 Estrutura do Projeto

etl-santander/ ├── etl.py # Script principal ├── SDW2023.csv # Base de clientes ├── resultado_final.json # Resultado gerado └── README.md # Documentação

Tecnologias





Python



Pandas



Ollama



Llama 3.2



JSON

Referência

Desafio original: Santander Dev Week 2023


