# Laboratório de Malwares Simulados com Python

Projeto educacional para estudar, em ambiente controlado, dois conceitos comuns em segurança da informação: ransomware e keylogger. As demonstrações foram limitadas a arquivos criados para o laboratório e a texto digitado voluntariamente no terminal.

## Objetivos

- Entender o fluxo básico de criptografia e recuperação de arquivos.
- Observar como entradas digitadas podem ser registradas por um programa.
- Identificar riscos e relacionar cada demonstração a medidas defensivas.
- Praticar organização, documentação e versionamento de um projeto Python.

## Estrutura

```text
projeto_malwares_simulados/
├── README.md
├── requirements.txt
├── ransomware/
│   ├── simulador.py
│   └── arquivos_teste/
│       ├── exemplo1.txt
│       └── exemplo2.txt
├── keylogger_simulado/
│   ├── simulador.py
│   └── logs/
└── images/
```

## Requisitos

- Python 3.10 ou superior.
- Biblioteca `cryptography`.

Instalação:

```bash
python -m pip install -r requirements.txt
```

## 1. Ransomware simulado

O script cria uma chave local e utiliza Fernet para criptografar somente os arquivos presentes em `ransomware/arquivos_teste/`. A descriptografia também atua exclusivamente nessa pasta. Os arquivos de exemplo podem ser recriados a qualquer momento.

Execução:

```bash
python ransomware/simulador.py
```

No menu, escolha:
1. Criar arquivos de teste.
2. Criptografar arquivos da pasta de laboratório.
3. Descriptografar arquivos da pasta de laboratório.
4. Sair.

A chave é salva em `ransomware/chave.key`. Sem ela, os arquivos criptografados não poderão ser recuperados por este programa. A mensagem de resgate é apenas demonstrativa: não existe cobrança, comunicação externa ou tentativa de afetar arquivos fora da pasta definida.

**Cuidados:** execute em uma cópia do projeto, não coloque documentos pessoais na pasta de teste e não apague a chave enquanto houver arquivos criptografados.

## 2. Keylogger simulado

O programa solicita que a pessoa digite uma frase de teste no próprio terminal e registra o conteúdo informado em `keylogger_simulado/logs/registro.txt`, com data e hora. É uma demonstração explícita e consentida: não monitora teclado globalmente, não funciona em segundo plano, não tenta ocultar sua execução e não transmite informações.

Execução:

```bash
python keylogger_simulado/simulador.py
```

Digite apenas conteúdo fictício. O arquivo de log pode ser apagado ao final do exercício.

## 3. Reflexão sobre defesa

### Prevenção
- Manter sistema operacional, navegador e aplicativos atualizados.
- Utilizar antivírus/EDR confiável e manter a proteção em tempo real ativa.
- Baixar programas somente de fontes confiáveis.
- Desconfiar de anexos, links e solicitações inesperadas.
- Utilizar autenticação multifator e senhas únicas.
- Manter cópias de segurança offline ou imutáveis e testar a restauração.

### Detecção
- Observar alterações inesperadas em grande quantidade de arquivos.
- Investigar processos desconhecidos e programas iniciados automaticamente.
- Monitorar conexões de rede incomuns e alertas do antivírus.
- Verificar logs de sistema e eventos de segurança.

### Mitigação e resposta
- Desconectar da rede o equipamento suspeito para limitar a propagação.
- Acionar a equipe responsável por segurança ou suporte técnico.
- Preservar evidências e registrar horários e sintomas.
- Não conectar backups ao equipamento comprometido antes de verificar o ambiente.
- Restaurar dados a partir de cópias confiáveis após a contenção e limpeza.

### Controles complementares
- **Firewall:** reduz conexões não autorizadas e limita comunicações de rede.
- **Sandbox:** permite analisar arquivos suspeitos em ambiente isolado.
- **Privilégio mínimo:** reduz o impacto de processos comprometidos.
- **Conscientização:** ajuda a reconhecer phishing e engenharia social.

## 4. Conclusão

A prática demonstra que a criptografia pode ser utilizada tanto para proteger informações quanto para impedir o acesso a elas quando aplicada de forma maliciosa. Também mostra que o registro de entradas pode expor informações digitadas, reforçando a importância de executar apenas programas confiáveis. A principal defesa combina atualizações, controle de acesso, monitoramento, conscientização e backups testados.

## Limites do laboratório

Este projeto não implementa persistência, evasão, captura global ou oculta de teclado, propagação, exclusão de backups, comunicação com servidores ou envio de registros por e-mail. Todas as operações são locais e limitadas às pastas do próprio projeto.
