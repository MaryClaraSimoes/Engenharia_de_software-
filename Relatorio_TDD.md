# Relatório da Atividade: Test-Driven Development (TDD)

## Introdução
O Desenvolvimento Orientado a Testes (TDD) é uma metodologia ágil que enfatiza a criação de testes antes da implementação do código. O ciclo do TDD é composto por três etapas principais:

1. **Red**: Escrever um teste que falha, pois a funcionalidade ainda não foi implementada.
2. **Green**: Implementar o código mínimo necessário para fazer o teste passar.
3. **Refactor**: Refatorar o código para torná-lo mais eficiente e limpo, garantindo que os testes continuem passando.

### Ferramentas Utilizadas
- **Pytest**: Framework de testes para Python, utilizado para escrever e executar testes automatizados.
- **Git**: Sistema de controle de versão, utilizado para versionar o código e acompanhar as mudanças.

## Aplicação Prática
Nesta atividade, desenvolvemos um Gerenciador de Tarefas (To-Do List) utilizando TDD. Cada tarefa possui os seguintes atributos:
- `id`: Identificador único.
- `título`: Título da tarefa.
- `descrição`: Descrição detalhada da tarefa.
- `status`: Indica se a tarefa está concluída ou pendente.

### Passo a Passo
1. **Planejamento**: Definimos os requisitos do sistema e as funcionalidades principais (CRUD de tarefas).
2. **Escrita de Testes**: Criamos testes unitários para cada funcionalidade utilizando o Pytest.
3. **Desenvolvimento**: Implementamos o código necessário para fazer os testes passarem.
4. **Refatoração**: Melhoramos o código, garantindo que todos os testes continuassem passando.

O código foi versionado utilizando Git e documentado para facilitar a compreensão e manutenção.