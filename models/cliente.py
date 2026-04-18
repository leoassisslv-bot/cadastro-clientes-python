class Cliente:
    def __init__(self, nome, email, telefone, cliente_id=None):
        self.id = cliente_id
        self.nome = nome
        self.email = email
        self.telefone = telefone