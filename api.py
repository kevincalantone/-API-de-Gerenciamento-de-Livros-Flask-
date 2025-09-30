from flask import Flask, jsonify, request

app = Flask(__name__)


livros = [
    {
        'id': 1,
        'titulo': 'Maquiavel - O principe',
        'Autor': 'Nicolau Maquiavel ',

    },
    {
        'id': 2,
        'titulo': 'O senhor do Anéis -  A sociedade do anel',
        'Autor': 'J.R.R Tolkien ',

    },
    {
        'id': 3,
        'titulo': 'Ayrton Senna',
        'Autor': 'Ernesto Rodrigues',

    }
]
#CONSULTAR (TODOS)
@app.route('/livros',methods=['GET'])
def obter_livros():
    return jsonify(livros)
    
#CONSULTAR ID()
@app.route('/livros/<int:id>',methods=['GET'])
def obter_livro_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)

#EDITAR()
@app.route('/livros/<int:id>',methods=['PUT'])
def editar_livro_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])
#CRIAR()
@app.route('/livros',methods=['POST'])
def incluir_novo_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)

    return jsonify(livros)
#EXCLUIR()
@app.route('/livros/<int:id>',methods=['DELETE'])
def excluir_livros(id):
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]
        return jsonify(livros)
    


app.run(port=5000,host='localhost',debug=True)
    
