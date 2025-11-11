# Sassy Square Site

Website da Sassy Square Marketing Agency

## Gerenciador de Clientes (Desktop)

Este repositório agora inclui um aplicativo desktop simples desenvolvido em Python/Tkinter para Windows (também funciona em macOS e Linux) que auxilia no controle de clientes e cálculo de preços dos serviços da agência.

### Recursos principais

- Cadastro e edição de clientes com informações de contato e notas.
- Registro de múltiplos serviços por cliente.
- Formulário para cálculo do valor sugerido de cada serviço considerando horas trabalhadas, valor da hora, custos de equipamentos, outros custos e percentual de markup.
- Resumo automático do custo base e do valor sugerido para facilitar a precificação.
- Interface com visual inspirado nas cores vibrantes do site da Sassy Square para uma experiência consistente com a marca.
- Armazenamento dos dados em um arquivo JSON localizado em `~/.sassy_square/clients.json`.

### Pré-requisitos

- Python 3.9 ou superior instalado.

### Como executar

1. Crie e ative um ambiente virtual (opcional, mas recomendado).
2. Execute o aplicativo com o comando:

   ```bash
   python -m app.main
   ```

O aplicativo abrirá uma janela onde é possível gerenciar os clientes e seus serviços.

### Estrutura do projeto

- `app/data_store.py`: funções de persistência dos dados em JSON e modelos de cliente/serviço.
- `app/main.py`: interface gráfica construída com Tkinter.

### Exportando dados

Os dados ficam em `~/.sassy_square/clients.json`. É possível fazer backup ou importar os dados para outra máquina copiando este arquivo.
