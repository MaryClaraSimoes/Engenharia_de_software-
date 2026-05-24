"""
Testes para o Gerenciador de Tarefas (To-Do List).
"""

import pytest
from todo import criar_tarefa, listar_tarefas, atualizar_tarefa, deletar_tarefa

def test_criar_tarefa():
    """Testa a criação de uma nova tarefa."""
    tarefa = criar_tarefa("Estudar Python", "Revisar conceitos de TDD")
    assert tarefa.titulo == "Estudar Python"
    assert tarefa.descricao == "Revisar conceitos de TDD"
    assert tarefa.status == "pendente"

def test_listar_tarefas():
    """Testa a listagem de tarefas."""
    criar_tarefa("Tarefa 1", "Descrição 1")
    criar_tarefa("Tarefa 2", "Descrição 2")
    tarefas = listar_tarefas()
    assert len(tarefas) == 2

def test_atualizar_tarefa():
    """Testa a atualização de uma tarefa."""
    tarefa = criar_tarefa("Tarefa Antiga", "Descrição Antiga")
    atualizar_tarefa(tarefa.id, titulo="Tarefa Nova", descricao="Descrição Nova", status="concluída")
    assert tarefa.titulo == "Tarefa Nova"
    assert tarefa.descricao == "Descrição Nova"
    assert tarefa.status == "concluída"

def test_deletar_tarefa():
    """Testa a remoção de uma tarefa."""
    tarefa = criar_tarefa("Tarefa para Deletar", "Descrição")
    deletar_tarefa(tarefa.id)
    tarefas = listar_tarefas()
    assert len(tarefas) == 0