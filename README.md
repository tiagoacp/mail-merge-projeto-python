# ✉️ Mail Merge Automator

Este é um script em **Python** desenvolvido para automatizar a criação de cartas personalizadas. O projeto lê uma lista de nomes e um modelo de carta, gerando um documento individual para cada pessoa automaticamente.

## ⚙️ Como Funciona
1. O script acessa um arquivo de texto contendo uma lista de nomes.
2. Ele lê um modelo de carta que contém um *placeholder* (marcador de posição), como `[name]`.
3. Para cada nome na lista, o script substitui o marcador pelo nome real.
4. Um novo arquivo `.txt` é salvo para cada destinatário em uma pasta de saída.

## 🚀 Funcionalidades
- **Manipulação de Arquivos (File I/O)**: Uso de métodos como `readlines()`, `read()` e `write()`.
- **Tratamento de Strings**: Uso do método `strip()` para remover espaços e quebras de linha indesejadas dos nomes.
- **Automação**: Capacidade de gerar centenas de documentos em questão de segundos.

## 🛠️ Tecnologias
- **Python 3**
- Bibliotecas nativas do Python para manipulação de sistema de arquivos.

## 📂 Estrutura de Pastas
- `main.py`: Código principal com a lógica de substituição.
- `Input/`: Contém os nomes dos convidados e o modelo da carta.
- `Output/`: Local onde as cartas finalizadas são geradas.