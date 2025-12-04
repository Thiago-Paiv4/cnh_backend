# app.py
from flask import Flask, jsonify, request, abort
from database import init_db
from models import (
    listar_cnhs,
    obter_cnh_por_id,
    criar_cnh,
    atualizar_cnh,
    deletar_cnh,
    CNH,
)

app = Flask(__name__)

initialized = False

@app.before_request
def inicializar_banco():
    init_db()
    initialized = True


# CREATE - Criar nova CNH
@app.route("/cnhs", methods=["POST"])
def rota_criar_cnh():
    dados = request.get_json() or {}

    campos_obrigatorios = [
        "nome", "primeira_habilitacao", "nascimento_data", "nascimento_local",
        "uf_nascimento", "emissao", "validade", "identidade",
        "emissor", "cpf", "registro", "categoria", "nacionalidade", "filiacao1"
    ]

    for campo in campos_obrigatorios:
        if campo not in dados:
            abort(400, description=f"Campo '{campo}' é obrigatório.")

    cnh = criar_cnh(
        dados["nome"],
        dados["primeira_habilitacao"],
        dados["nascimento_data"],
        dados["nascimento_local"],
        dados["uf_nascimento"],
        dados["emissao"],
        dados["validade"],
        dados["identidade"],
        dados["emissor"],
        dados["cpf"],
        dados["registro"],
        dados["categoria"],
        dados["nacionalidade"],
        dados["filiacao1"],
    )

    return jsonify(cnh.to_dict()), 201


# READ - Listar CNHs
@app.route("/cnhs", methods=["GET"])
def rota_listar_cnhs():
    cnhs = listar_cnhs()
    return jsonify([c.to_dict() for c in cnhs]), 200


# READ - Obter CNH por ID
@app.route("/cnhs/<int:id_cnh>", methods=["GET"])
def rota_obter_cnh(id_cnh):
    cnh = obter_cnh_por_id(id_cnh)
    if not cnh:
        abort(404, description="CNH não encontrada.")
    return jsonify(cnh.to_dict()), 200


# UPDATE - Atualizar CNH
@app.route("/cnhs/<int:id_cnh>", methods=["PUT"])
def rota_atualizar_cnh(id_cnh):
    cnh = obter_cnh_por_id(id_cnh)
    if not cnh:
        abort(404, description="CNH não encontrada.")

    dados = request.get_json() or {}

    # Atualiza apenas os campos enviados
    for campo in [
        "nome", "primeira_habilitacao", "nascimento_data", "nascimento_local",
        "uf_nascimento", "emissao", "validade", "identidade", "emissor",
        "cpf", "registro", "categoria", "nacionalidade", "filiacao1"
    ]:
        if campo in dados:
            setattr(cnh, campo, dados[campo])

    cnh = atualizar_cnh(cnh)
    return jsonify(cnh.to_dict()), 200


# DELETE - Deletar CNH
@app.route("/cnhs/<int:id_cnh>", methods=["DELETE"])
def rota_deletar_cnh(id_cnh):
    ok = deletar_cnh(id_cnh)
    if not ok:
        abort(404, description="CNH não encontrada.")
    return jsonify({"mensagem": "CNH removida com sucesso."}), 200


if __name__ == "__main__":
    app.run(debug=True)
