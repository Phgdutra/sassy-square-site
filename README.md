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
2. Execute o aplicativo com um dos comandos abaixo:

   ```bash
   python -m app.main
   ```

   ou

   ```bash
   python run_app.py
   ```

O aplicativo abrirá uma janela onde é possível gerenciar os clientes e seus serviços.

### Estrutura do projeto

- `app/data_store.py`: funções de persistência dos dados em JSON e modelos de cliente/serviço.
- `app/main.py`: interface gráfica construída com Tkinter.

### Exportando dados

Os dados ficam em `~/.sassy_square/clients.json`. É possível fazer backup ou importar os dados para outra máquina copiando este arquivo.

### Criando executável para Windows

Para gerar um `.exe` autônomo e distribuir para outras máquinas Windows:

1. Garanta que está utilizando o Windows e que tem o Python 3.9+ instalado.
2. (Opcional) Crie e ative um ambiente virtual: `python -m venv .venv` seguido de `\.venv\Scripts\activate`.
3. Instale o PyInstaller: `pip install pyinstaller`.
4. Execute o script de empacotamento:

   ```bash
   python build_executable.py
   ```

O executável ficará disponível em `dist/SassySquareManager/SassySquareManager.exe`. Copie toda a pasta `SassySquareManager` para outra máquina para executar o aplicativo sem precisar instalar o Python. Ao rodar o `.exe`, os dados continuarão sendo salvos em `C:\Usuários\SEU_USUARIO\.sassy_square\clients.json`.
