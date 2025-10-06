# 🎬 Sistema de Locadora de Filmes (CLI)

Este projeto é um **sistema de locadora de filmes** desenvolvido em **Python**, executado no terminal (linha de comando).  
O programa permite o **cadastro de filmes e clientes**, a **realização de locações** com controle de estoque e o **gerenciamento de relatórios financeiros**.

---

## 📋 Funcionalidades Principais

O sistema é dividido em **quatro módulos principais**, acessíveis pelo menu inicial:

1. **Catálogo de Filmes**
2. **Clientes**
3. **Locações**
4. **Relatórios**

---

## 🚀 Como Executar

1. **Certifique-se de ter o Python instalado** (versão 3.10+ recomendada).  
   Para verificar:
   ```bash
   python --version
   
🧩 **Estrutura do Programa**

🔹 1. Catálogo de Filmes

Permite cadastrar, listar, atualizar e remover filmes.

➕ Cadastrar Filme

Solicita:

Código (único)

Título

Categoria (Ação, Drama, etc.)

Preço da diária

Quantidade disponível

Impede cadastro duplicado e valida valores numéricos.

📄 Listar Filmes

Exibe todos os filmes cadastrados em ordem alfabética pelo título.

🔄 Atualizar Estoque

Permite adicionar ou remover unidades de um filme pelo código.

Impede que o estoque fique negativo.

❌ Remover Filme

Remove um filme caso ele não tenha sido alugado anteriormente.

🔹 2. Clientes

Gerencia o cadastro e remoção de clientes.

➕ Cadastrar Cliente

Solicita CPF, nome e telefone.

Impede CPFs duplicados.

📄 Listar Clientes

Exibe todos os clientes cadastrados em ordem alfabética.

❌ Remover Cliente

Só é possível remover um cliente se ele não tiver locações registradas.

🔹 3. Locações

Gerencia o processo de locação dos filmes para os clientes.

🛒 Iniciar Locação

Cria ou zera o carrinho do cliente, vinculado ao CPF.

➕ Adicionar Filme ao Carrinho

Solicita o CPF do cliente, o código do filme e a quantidade de dias de locação.

Verifica disponibilidade no estoque.

➖ Remover Filme do Carrinho

Remove um filme específico do carrinho do cliente.

👀 Ver Carrinho

Exibe todos os filmes no carrinho, com subtotal de locação.

✅ Finalizar Locação

Aplica desconto percentual (0–100%)

Calcula o valor total

Debita o estoque dos filmes alugados

Registra a locação no histórico

Limpa o carrinho do cliente

🔹 4. Relatórios

Exibe informações financeiras e operacionais da locadora.

💰 Total Faturado

Soma o valor total de todas as locações realizadas.

📊 Ticket Médio

Calcula o valor médio por locação.

🎞️ Filme Mais Alugado

Mostra o filme que foi mais vezes alugado.

⚠️ Estoque Baixo

Permite definir um limite mínimo de estoque, listando os filmes abaixo ou igual a esse valor.

🧠 Estrutura Interna (Memória)

O programa utiliza dicionários e listas para armazenar dados enquanto está em execução:

Estrutura &	Descrição

Filmes:	Armazena os filmes cadastrados

Clientes: Armazena os dados dos clientes
Carrinhos: Mantém o carrinho de locação de cada cliente

Locações: Guarda o histórico de locações concluídas

💾 Observação: os dados não são salvos em arquivo, portanto são perdidos ao encerrar o programa.

⚙️ Tecnologias Utilizadas

Python 3

Tipagem via typing (Dict, List, Tuple)

Estrutura modular e menus aninhados

Manipulação de dados em memória

🧑‍💻 Autor

Desenvolvido por Pedro Henrique Santos Silva

📅 Projeto acadêmico — Simulação de locadora em Python

🎯 Foco: prática de estruturas de dados, validação de entrada, modularização e uso de funções para organização de código.

📝 Licença

Este projeto é de uso educacional e livre para estudo e modificação.