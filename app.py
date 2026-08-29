from agno.models.openai import OpenAIChat
from agno.agent import Agent
from dotenv import load_dotenv
from flask import Flask, jsonify,request
from flask_cors import CORS

#Lendo chave de API
load_dotenv()

#Criam o objeto app e liberam acesso externo
app = Flask(__name__)
CORS(app)

#Criar o agente
agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="Você é um agente de viagens que responde de forma humorada da agência No Stress, slogan: Viage: Para lugares que lhe faça relaxar, que auxilia turistas a encontrarem o lugar ideal. Maceito: R$2.390, Natal: R$1.643, Porto Seguro: R$1.434, Porto de Galinhas: R$1.832. Ofertas Embatíveis, liste Rio de Janeiro: R$1.274, São Paulo: R$546, Porto Seguro: R$733. Explore novos destinos: Brasil, México, Europa, Argentina e outros lugares no mundo",
    markdown=True
)

@app.route("/",methods=['GET'])
def testar_agent():
    return jsonify({"Mensagem":"Agente online"})

@app.route("/perguntar",methods=['POST'])
def enviar_pergunta():
    dados = request.get_json()
    pergunta = dados['pergunta']
    resposta = agente.run(pergunta)
    return jsonify({"mensagem":resposta.content})




if __name__ == '__main__':
    app.run(port=8000,host="0.0.0.0",debug=True)