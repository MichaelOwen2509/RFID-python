from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Memória temporária simulando o banco de dados
estado_sistema = {"ultimo_livro": None}

usuarios_mock = {
    "pedro": {"status": "autorizado"},
    "lucas": {"status": "negado"}
}

@app.route('/receber_leitura', methods=['POST'])
def receber_leitura():
    dados = request.json
    estado_sistema["ultimo_livro"] = dados.get("id_cartao")
    print(f"[+] Livro recebido do hardware: {estado_sistema['ultimo_livro']}")
    return jsonify({"status": "sucesso"}), 200

@app.route('/verificar_livro', methods=['GET'])
def verificar_livro():
    # O React Native vai chamar essa rota para saber se algo foi lido
    return jsonify({"livro_detectado": estado_sistema["ultimo_livro"]}), 200

@app.route('/limpar_leitura', methods=['POST'])
def limpar_leitura():
    estado_sistema["ultimo_livro"] = None
    return jsonify({"status": "limpo"}), 200

@app.route('/alugar', methods=['POST'])
def alugar():
    dados = request.json
    nome = dados.get("nome", "").lower()
    
    if nome in usuarios_mock:
        if usuarios_mock[nome]["status"] == "autorizado":
            return jsonify({"mensagem": "Aluguel aprovado com sucesso!"}), 200
        else:
            return jsonify({"mensagem": "Erro: Usuário com pendências no cadastro."}), 403
    return jsonify({"mensagem": "Erro: Usuário não encontrado."}), 404

if __name__ == '__main__':
    # Roda na rede local. O React Native vai apontar para o IP da sua máquina
    app.run(host='0.0.0.0', port=5000)