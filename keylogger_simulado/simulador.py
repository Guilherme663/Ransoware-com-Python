from datetime import datetime
from pathlib import Path

PASTA_LOGS = Path(__file__).resolve().parent / "logs"
ARQUIVO_LOG = PASTA_LOGS / "registro.txt"


def registrar_entrada():
    print("Demonstração consentida de registro de texto.")
    print("Digite somente uma frase fictícia. A entrada será salva localmente.")
    texto = input("\nTexto de teste: ")

    PASTA_LOGS.mkdir(parents=True, exist_ok=True)
    horario = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %z")

    with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{horario}] {texto}\n")

    print(f"\nRegistro salvo em: {ARQUIVO_LOG}")


if __name__ == "__main__":
    registrar_entrada()
