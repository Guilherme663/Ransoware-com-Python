from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

PASTA = Path(__file__).resolve().parent / "arquivos_teste"
ARQUIVO_CHAVE = Path(__file__).resolve().parent / "chave.key"
EXTENSAO = ".simulado"


def criar_arquivos():
    PASTA.mkdir(parents=True, exist_ok=True)
    exemplos = {
        "exemplo1.txt": "Este é um arquivo fictício para o laboratório.\n",
        "exemplo2.txt": "Nenhum documento pessoal deve ser usado neste teste.\n",
    }
    for nome, conteudo in exemplos.items():
        caminho = PASTA / nome
        if not caminho.exists() and not caminho.with_name(nome + EXTENSAO).exists():
            caminho.write_text(conteudo, encoding="utf-8")
    print(f"Arquivos de teste disponíveis em: {PASTA}")


def obter_chave():
    if not ARQUIVO_CHAVE.exists():
        ARQUIVO_CHAVE.write_bytes(Fernet.generate_key())
        print(f"Chave criada em: {ARQUIVO_CHAVE}")
    return ARQUIVO_CHAVE.read_bytes()


def criptografar():
    chave = obter_chave()
    fernet = Fernet(chave)
    arquivos = [p for p in PASTA.glob("*.txt") if p.is_file()]
    if not arquivos:
        print("Nenhum arquivo .txt disponível. Crie os arquivos de teste primeiro.")
        return

    for arquivo in arquivos:
        destino = arquivo.with_name(arquivo.name + EXTENSAO)
        destino.write_bytes(fernet.encrypt(arquivo.read_bytes()))
        arquivo.unlink()
        print(f"Criptografado: {arquivo.name}")

    (PASTA / "LEIA-ME-RESGATE.txt").write_text(
        "SIMULAÇÃO EDUCACIONAL\n"
        "Os arquivos desta pasta foram criptografados pelo laboratório.\n"
        "Use a opção de descriptografia do próprio programa para recuperá-los.\n"
        "Não existe cobrança ou contato externo.\n",
        encoding="utf-8",
    )


def descriptografar():
    if not ARQUIVO_CHAVE.exists():
        print("Chave não encontrada. Não é possível descriptografar.")
        return

    fernet = Fernet(ARQUIVO_CHAVE.read_bytes())
    arquivos = list(PASTA.glob(f"*{EXTENSAO}"))
    if not arquivos:
        print("Nenhum arquivo criptografado encontrado.")
        return

    for arquivo in arquivos:
        try:
            conteudo = fernet.decrypt(arquivo.read_bytes())
            nome_original = arquivo.name[:-len(EXTENSAO)]
            (PASTA / nome_original).write_bytes(conteudo)
            arquivo.unlink()
            print(f"Recuperado: {nome_original}")
        except InvalidToken:
            print(f"Não foi possível validar a chave para: {arquivo.name}")

    nota = PASTA / "LEIA-ME-RESGATE.txt"
    if nota.exists():
        nota.unlink()


def menu():
    PASTA.mkdir(parents=True, exist_ok=True)
    while True:
        print("\n=== Ransomware simulado ===")
        print("1 - Criar arquivos de teste")
        print("2 - Criptografar arquivos de teste")
        print("3 - Descriptografar arquivos de teste")
        print("4 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            criar_arquivos()
        elif opcao == "2":
            criptografar()
        elif opcao == "3":
            descriptografar()
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
