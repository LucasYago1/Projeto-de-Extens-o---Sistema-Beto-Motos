# 🏍️ Sistema de Controle de Estoque - Beto Motos

## 📖 Sobre o Projeto
Sistema desktop desenvolvido para automatizar e otimizar a gestão de inventário da oficina mecânica **Beto Motos**. O projeto substitui o controle manual, garantindo rastreabilidade de peças, gestão ágil de fornecedores e geração automática de alertas para itens em estoque crítico. 

Este software aplica conceitos práticos de programação orientada a eventos, persistência de dados em banco relacional e manipulação de arquivos estáticos em um cenário real de negócios.

## 🛠️ Tecnologias Utilizadas
* **Python 3.x**
* **Tkinter:** Construção da Interface Gráfica de Usuário (GUI).
* **SQLite3:** Banco de dados relacional embutido para persistência local e offline.
* **FPDF:** Biblioteca para geração programática de relatórios em formato PDF.
* **PyInstaller:** Empacotamento da aplicação em um executável standalone (`.exe`).

## ✨ Funcionalidades Principais
* **Autenticação:** Acesso restrito por credenciais (Login/Senha).
* **CRUD de Fornecedores:** Cadastro de empresas parceiras com validação de integridade (prevenção contra deleção de fornecedores vinculados a peças ativas).
* **Gestão de Peças:** Controle de estoque com definição de limites mínimos, categorias e vinculação de chave estrangeira (FK) ao fornecedor.
* **Fluxo de Caixa/Movimentações:** Registro de entradas e saídas com trava de segurança (impede saída de quantidade superior ao saldo em estoque).
* **Relatórios Dinâmicos:** Exportação automática de balanço mensal em PDF listando histórico de movimentações e alertas de estoque baixo.

## 🏗️ Estrutura do Banco de Dados
A arquitetura do banco foi desenhada com as seguintes tabelas e relações:
* `Usuarios` (Autenticação)
* `Fornecedores` (ID, Nome_Empresa, Telefone, Email)
* `Pecas` (ID, Nome, Marca, Categoria, Estoque_Minimo, Quantidade_Atual, ID_Fornecedor)
* `Movimentacoes` (ID, Tipo_Movimento, Quantidade, Data, ID_Peca)

## ▶️ Como Executar o Projeto

### Opção 1: Uso Direto (Usuário Final)
Se você deseja apenas testar a aplicação compilada:
1. Faça o download do arquivo executável final e da imagem `logo.png`.
2. Mantenha os dois arquivos na mesma pasta.
3. Execute o `.exe`. O banco de dados será gerado automaticamente no primeiro acesso.
4. **Acesso Padrão:** Usuário: `admin` | Senha: `admin123`

### Opção 2: Modo Desenvolvedor (Código-Fonte)
Certifique-se de ter o Python 3 instalado.
1. Clone este repositório.
2. Instale as dependências necessárias:
```bash
   pip install fpdf


##Execute o arquivo principal:

   python main.py



##📄 Autores
Projeto desenvolvido pela equipe:

Lucas Yago Barankievicz

Hamidri de Souza Prestes

Gean Rodrigues Duffeck

Pedro Henrique Vieira Simões