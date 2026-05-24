"""
Módulo para gerenciamento de tarefas (To-Do List).

Cada tarefa possui os seguintes atributos:
- id: Identificador único.
- título: Título da tarefa.
- descrição: Descrição detalhada.
- status: Indica se a tarefa está concluída ou pendente.
"""

class Tarefa:
    """Classe que representa uma tarefa."""

    def __init__(self, id, titulo, descricao, status="pendente"):
        """
        Inicializa uma nova tarefa.

        Args:
            id (int): Identificador único da tarefa.
            titulo (str): Título da tarefa.
            descricao (str): Descrição da tarefa.
            status (str): Status da tarefa ("pendente" ou "concluída").
        """
        self.id = id
        self.titulo = titulo
        self.descricao = descricao
        self.status = status


tarefas = []

def criar_tarefa(titulo, descricao):
    """
    Cria uma nova tarefa e a adiciona à lista de tarefas.

    Args:
        titulo (str): Título da tarefa.
        descricao (str): Descrição da tarefa.

    Returns:
        Tarefa: A tarefa criada.
    """
    id = len(tarefas) + 1
    nova_tarefa = Tarefa(id, titulo, descricao)
    tarefas.append(nova_tarefa)
    return nova_tarefa

def listar_tarefas():
    """
    Lista todas as tarefas.

    Returns:
        list: Lista de tarefas.
    """
    return tarefas

def atualizar_tarefa(id, titulo=None, descricao=None, status=None):
    """
    Atualiza uma tarefa existente.

    Args:
        id (int): Identificador da tarefa.
        titulo (str, optional): Novo título.
        descricao (str, optional): Nova descrição.
        status (str, optional): Novo status.

    Returns:
        Tarefa: A tarefa atualizada ou None se não encontrada.
    """
    for tarefa in tarefas:
        if tarefa.id == id:
            if titulo:
                tarefa.titulo = titulo
            if descricao:
                tarefa.descricao = descricao
            if status:
                tarefa.status = status
            return tarefa
    return None

def deletar_tarefa(id):
    """
    Remove uma tarefa da lista.

    Args:
        id (int): Identificador da tarefa.

    Returns:
        bool: True se a tarefa foi removida, False caso contrário.
    """
    global tarefas
    tarefas = [tarefa for tarefa in tarefas if tarefa.id != id]
    return True