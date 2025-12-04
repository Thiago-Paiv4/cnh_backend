# models.py
from dataclasses import dataclass
from database import get_connection


@dataclass
class CNH:
    id: int
    nome: str
    primeira_habilitacao: str
    nascimento_data: str
    nascimento_local: str
    uf_nascimento: str
    emissao: str
    validade: str
    identidade: int
    emissor: str
    cpf: str
    registro: int
    categoria: str
    nacionalidade: str
    filiacao1: str

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "primeira_habilitacao": self.primeira_habilitacao,
            "nascimento_data": self.nascimento_data,
            "nascimento_local": self.nascimento_local,
            "uf_nascimento": self.uf_nascimento,
            "emissao": self.emissao,
            "validade": self.validade,
            "identidade": self.identidade,
            "emissor": self.emissor,
            "cpf": self.cpf,
            "registro": self.registro,
            "categoria": self.categoria,
            "nacionalidade": self.nacionalidade,
            "filiacao1": self.filiacao1,
        }


def cnh_from_row(row):
    return CNH(
        id=row["id"],
        nome=row["nome"],
        primeira_habilitacao=row["primeira_habilitacao"],
        nascimento_data=row["nascimento_data"],
        nascimento_local=row["nascimento_local"],
        uf_nascimento=row["uf_nascimento"],
        emissao=row["emissao"],
        validade=row["validade"],
        identidade=row["identidade"],
        emissor=row["emissor"],
        cpf=row["cpf"],
        registro=row["registro"],
        categoria=row["categoria"],
        nacionalidade=row["nacionalidade"],
        filiacao1=row["filiacao1"],
    )


# ========== Funções de acesso ao banco ==========

def listar_cnhs():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM cnhs")
    rows = cur.fetchall()
    conn.close()
    return [cnh_from_row(r) for r in rows]


def obter_cnh_por_id(id_cnh):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM cnhs WHERE id = ?", (id_cnh,))
    row = cur.fetchone()
    conn.close()
    if row:
        return cnh_from_row(row)
    return None


def criar_cnh(nome, primeira_habilitacao, nascimento_data, nascimento_local,
              uf_nascimento, emissao, validade, identidade, emissor,
              cpf, registro, categoria, nacionalidade, filiacao1):

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO cnhs (
            nome, primeira_habilitacao, nascimento_data, nascimento_local,
            uf_nascimento, emissao, validade, identidade, emissor,
            cpf, registro, categoria, nacionalidade, filiacao1
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            nome, primeira_habilitacao, nascimento_data, nascimento_local,
            uf_nascimento, emissao, validade, identidade, emissor,
            cpf, registro, categoria, nacionalidade, filiacao1
        ),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return obter_cnh_por_id(new_id)


def atualizar_cnh(cnh):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        UPDATE cnhs
           SET nome = ?, primeira_habilitacao = ?, nascimento_data = ?, nascimento_local = ?,
               uf_nascimento = ?, emissao = ?, validade = ?, identidade = ?, emissor = ?,
               cpf = ?, registro = ?, categoria = ?, nacionalidade = ?, filiacao1 = ?
         WHERE id = ?
        """,
        (
            cnh.nome, cnh.primeira_habilitacao, cnh.nascimento_data, cnh.nascimento_local,
            cnh.uf_nascimento, cnh.emissao, cnh.validade, cnh.identidade,
            cnh.emissor, cnh.cpf, cnh.registro, cnh.categoria, cnh.nacionalidade,
            cnh.filiacao1, cnh.id
        ),
    )
    conn.commit()
    conn.close()
    return cnh


def deletar_cnh(id_cnh):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM cnhs WHERE id = ?", (id_cnh,))
    conn.commit()
    deletou = cur.rowcount > 0
    conn.close()
    return deletou
