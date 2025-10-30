# Pesquisa de Lojas com Exportação para Excel

## Descrição

Este projeto é uma aplicação web que permite ao usuário buscar lojas ou serviços de interesse em um determinado local, retornando os resultados em formato visual (cards) com imagem, nome e telefone. O usuário também pode exportar os resultados para um arquivo Excel.

## Funcionalidades

- Pesquisa por termo de interesse (ex.: "loja de anéis") e local (ex.: "São Leopoldo")
- Exibição dos resultados em cards com:
  - Nome da loja
  - Imagem (quando disponível)
  - Telefone (quando disponível)
- Limite de resultados: até 5 por busca
- Botão "Transferir para Excel" para baixar um arquivo Excel com os dados

## Tecnologias Utilizadas

- **Python**: linguagem principal do backend
- **Flask**: servidor web e criação de rotas
- **Pandas**: manipulação e tratamento de dados
- **Openpyxl**: criação de arquivos Excel
- **HTML**: estrutura da página web
- **CSS**: estilização e layout da interface

## APIs Utilizadas

- **Google Custom Search API**:  
  Permite realizar pesquisas personalizadas no Google, retornando resultados relevantes com base em termos e local fornecidos pelo usuário. Utilizada para obter os nomes, imagens e possíveis telefones das lojas.

- **Google Search Engine ID (CX)**:  
  Identificador do mecanismo de pesquisa personalizado, que define **qual índice de pesquisa** será usado. Permite filtrar resultados e configurar preferências específicas da busca.
