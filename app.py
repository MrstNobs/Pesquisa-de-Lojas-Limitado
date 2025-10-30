from flask import Flask, request, jsonify, send_file # Importação de algumas funções da Biblioteca Flask
import requests # Importando a Biblioteca Requests
import pandas as pd
from io import BytesIO
import os # Importação para acessar o env(variaveis de ambiente)
from dotenv import load_dotenv # Carrega Automaticamente o .env
from flask_cors import CORS # Permite fazer requisição CROS-ORGIN(Cross-Origin Resource Sharing) portas dieferentes

# Lê o arquivo .env e colcoa no ambiente
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
SEARCH_ENGINE_KEY = os.getenv("GOOGLE_SEARCH_ENGINE_ID")

# Cria o servidor web
app = Flask(__name__)
CORS(app)

# Uma rota de busca
@app.route('/Buscar', methods=['POST'])
def BuscarLoja():
  # Pegas as informações pegas em Json
  data = request.json
  termo = data.get("pesquisa")
  local = data.get("local")
  
  # Caso de validação
  if not termo or not local:
    return jsonify({"erro": "Informe pesquisa e local"}), 400
  
  # pesquisa no google
  query = f"{termo} {local} telefone"

  # Monta uma requisição
  url = "https://www.googleapis.com/customsearch/v1"
  params = {
    "key": API_KEY,
    "cx": SEARCH_ENGINE_KEY,
    "q": query,
    "num": 5,
    # "searchType": "image"
  }
  response = requests.get(url, params=params)

  # Pega a resposta
  results = response.json().get("items", [])

  # Cria uma lista de lojas em JSON
  lojas = []
  for item in results:
    telefone = "N/A"
    pagemap = item.get("pagemap", {})

    # organization
    if "organization" in pagemap and pagemap["organization"]:
      telefone = pagemap["organization"][0].get("telephone", telefone)
    # localbusiness
    elif "localbusiness" in pagemap and pagemap["localbusiness"]:
      telefone = pagemap["localbusiness"][0].get("telephone", telefone)
    # metatags
    elif "metatags" in pagemap and pagemap["metatags"]:
     meta = pagemap["metatags"][0]
     telefone = meta.get("telephone", telefone) or meta.get("contact", telefone)

    loja = {
      "nome": item.get("title"),
      "telefone": telefone,
      "imagem": item.get("pagemap", {}).get("cse_image", [{}])[0].get("src", "")
    }
    lojas.append(loja)

  return jsonify(response.json())

@app.route('/exportar_excel', methods=['POST'])
def exportar_excel():
  data = request.json  # espera receber a lista de lojas
  if not data:
      return jsonify({"erro": "Nenhum dado para exportar"}), 400

  # Cria DataFrame
  df = pd.DataFrame(data)

  # Cria arquivo Excel em memória
  output = BytesIO()
  df.to_excel(output, index=False)
  output.seek(0)

  # Retorna arquivo para download
  return send_file(
    output,
    download_name="lojas.xlsx",
    as_attachment=True,
    mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
  )

if __name__ == '__main__':
  app.run(debug=True)