📚 Documentação da API de Gerenciamento de Livros (Flask)
Esta é uma API RESTful simples desenvolvida em Python utilizando o micro-framework Flask. Ela permite realizar operações CRUD (Criar, Ler, Atualizar e Deletar) em um recurso de livros, simulando um pequeno sistema de biblioteca.

A API é executada no localhost na porta 5000 e utiliza uma lista Python em memória como seu banco de dados temporário.

⚙️ Configuração Técnica
Detalhe	Valor
Framework	Flask
Linguagem	Python
Base URL	http://localhost:5000
Recurso Principal	/livros
Modo	Debug (debug=True)
Dados	Lista Python em memória (temporário)

Exportar para as Planilhas
🌐 Endpoints (Rotas)
A API possui 5 endpoints principais, cobrindo todas as operações CRUD no recurso /livros. O corpo das requisições (para POST e PUT) deve ser enviado no formato JSON.

1. Consultar Todos os Livros (GET)
Método	Endpoint	Descrição
GET	/livros	Retorna a lista completa de todos os livros cadastrados.

Exportar para as Planilhas
Exemplo de Resposta (200 OK):

JSON

[
    {
        "id": 1,
        "titulo": "Maquiavel - O principe",
        "Autor": "Nicolau Maquiavel "
    },
    // ... outros livros
]
2. Consultar Livro por ID (GET)
Método	Endpoint	Descrição
GET	/livros/<int:id>	Retorna os detalhes de um livro específico, buscando pelo ID.

Exportar para as Planilhas
Exemplo de Requisição: GET /livros/2

3. Criar Novo Livro (POST)
Método	Endpoint	Descrição
POST	/livros	Adiciona um novo livro à lista.

Exportar para as Planilhas
Corpo da Requisição (Exemplo):

JSON

{
    "id": 4,
    "titulo": "O Guia do Mochileiro das Galáxias",
    "Autor": "Douglas Adams"
}
4. Atualizar/Editar Livro (PUT)
Método	Endpoint	Descrição
PUT	/livros/<int:id>	Altera totalmente as informações de um livro existente, buscando pelo ID.

Exportar para as Planilhas
Exemplo de Requisição: PUT /livros/1

Corpo da Requisição (Exemplo):

JSON

{
    "titulo": "O Príncipe",
    "Autor": "Nicolau Maquiavel"
}
5. Excluir Livro (DELETE)
Método	Endpoint	Descrição
DELETE	/livros/<int:id>	Remove um livro específico da lista, buscando pelo ID.

Exportar para as Planilhas
Exemplo de Requisição: DELETE /livros/3

⚠️ Observações de Implementação
Persistência de Dados: Os dados dos livros estão armazenados em uma variável de lista Python (livros). Isso significa que todos os dados serão perdidos ao reiniciar o servidor da API. Para um uso em produção, seria necessário integrar um banco de dados (SQL ou NoSQL) para persistência real.

Endpoint DELETE: A função de exclusão está programada para retornar a lista completa após a exclusão do primeiro item correspondente ao ID, mas o loop encerra a execução prematuramente (após a primeira iteração). Em um código ideal, o return jsonify(livros) deveria estar fora do loop for para garantir a exclusão correta e o retorno da lista atualizada.
