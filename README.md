# QR Code Generator & Reader

Um gerador e leitor de códigos QR completo desenvolvido em Python, com interface web usando Streamlit e suporte para diferentes tipos de dados.

## Competências Técnicas Demonstradas

### Linguagens e Tecnologias

- **Python 3.11+** - Linguagem principal com type hints
- **Streamlit** - Framework para aplicações web interativas
- **Docker** - Containerização da aplicação
- **OpenCV** - Processamento de imagens e visão computacional
- **PIL/Pillow** - Manipulação avançada de imagens

### Bibliotecas Especializadas

- `qrcode` - Geração de códigos QR com correção de erro alta
- `pyzbar` - Decodificação de códigos de barras e QR
- `opencv-python` - Captura de webcam e processamento de frames
- `pytest` - Testes unitários

## Funcionalidades Implementadas

### 1. Gerador de QR Code

- Geração de QR codes para texto/URL, vCard (contatos) e eventos iCal
- Personalização completa de cores (preenchimento e fundo)
- Suporte a logotipos com redimensionamento automático
- Correção de erro nível H para máxima confiabilidade
- Download direto em formato PNG

### 2. Leitor de QR Code

- Leitura de QR codes de arquivos de imagem
- Captura em tempo real via webcam
- Processamento de múltiplos códigos simultaneamente
- Tratamento de erros para arquivos inexistentes

### 3. Utilitários de Dados Estruturados

- **vCard**: Geração de cartões de visita digitais com nome, telefone e email
- **iCal**: Criação de eventos de calendário com data/hora de início e fim
- Formatação padronizada seguindo especificações RFC

## Arquitetura do Projeto

```
qr-code-gen/
├── app/
│   ├── qr_generator.py    # Módulo de geração de QR codes
│   ├── qr_reader.py       # Módulo de leitura de QR codes
│   ├── utils.py           # Utilitários para vCard e iCal
│   └── web_app.py         # Interface web Streamlit
├── tests/                 # Testes unitários
├── requirements.txt       # Dependências Python
└── Dockerfile            # Configuração Docker
```

## Conceitos de Programação Aplicados

### Orientação a Objetos e Modularização

- Separação clara de responsabilidades em módulos distintos
- Funções especializadas com parâmetros tipados
- Reutilização de código através de imports

### Type Safety

- Type hints em todas as funções para melhor documentação
- Uso de Union types (`str | None`) para parâmetros opcionais
- Tipagem de retorno explícita (`List[str]`, `Image.Image`)

### Tratamento de Erros

- Exception handling para operações de arquivo
- Validação de entrada para captura de webcam
- Mensagens de erro informativas

### Boas Práticas de Desenvolvimento

- Estrutura de projeto organizada
- Gitignore configurado para Python
- Requirements.txt com dependências específicas
- Containerização Docker para portabilidade

## Como Executar

### Local

```bash
pip install -r requirements.txt
streamlit run app/web_app.py
```

### Docker

```bash
docker build -t qr-generator .
docker run -p 8501:8501 qr-generator
```

## Uso da Aplicação

1. **Modo URL/TEXT**: Digite qualquer texto ou URL
2. **Modo vCard**: Preencha dados de contato (nome, telefone, email)
3. **Modo Event**: Crie eventos de calendário com data/hora
4. **Personalização**: Escolha cores e adicione logo
5. **Download**: Baixe o QR code gerado em PNG

## Conhecimentos Demonstrados

- **Manipulação de Imagens**: Redimensionamento, composição e conversão de formatos
- **Estruturas de Dados**: Formatação de vCard e iCal seguindo padrões
- **Interface de Usuario**: Design intuitivo com Streamlit
- **Processamento de Video**: Captura e análise de frames em tempo real
- **DevOps Básico**: Containerização e gerenciamento de dependências
- **Versionamento**: Uso adequado do Git com .gitignore configurado

## Tecnologias de Apoio

- **BytesIO**: Manipulação de dados binários em memória
- **Datetime**: Processamento e formatação de datas
- **File Handling**: Upload e processamento de arquivos
- **Color Management**: Conversão e aplicação de cores personalizadas
