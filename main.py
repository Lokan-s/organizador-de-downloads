import os
import shutil

# Mapeamento de extensões para pastas
CATEGORIAS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".odt", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Musicas": [".mp3", ".wav", ".ogg", ".flac", ".aac"],
    "Planilhas": [".xlsx", ".xls", ".csv"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
}


def encontrar_categoria(extensao):
    for categoria, extensoes in CATEGORIAS.items():
        if extensao.lower() in extensoes:
            return categoria
    return "Outros"


def organizar_pasta(pasta):
    if not os.path.exists(pasta):
        print("Pasta não encontrada.")
        return

    arquivos = [f for f in os.listdir(pasta) if os.path.isfile(os.path.join(pasta, f))]

    if len(arquivos) == 0:
        print("Nenhum arquivo encontrado na pasta.")
        return

    print(f"\n{len(arquivos)} arquivo(s) encontrado(s). Organizando...\n")

    movidos = 0

    for arquivo in arquivos:
        extensao = os.path.splitext(arquivo)[1]
        categoria = encontrar_categoria(extensao)

        pasta_destino = os.path.join(pasta, categoria)

        # Cria a subpasta se não existir
        if not os.path.exists(pasta_destino):
            os.makedirs(pasta_destino)

        origem = os.path.join(pasta, arquivo)
        destino = os.path.join(pasta_destino, arquivo)

        # Evita sobrescrever arquivo com mesmo nome
        if os.path.exists(destino):
            print(f"⚠️  Ignorado (já existe): {arquivo}")
            continue

        shutil.move(origem, destino)
        print(f"✅ {arquivo} → {categoria}/")
        movidos += 1

    print(f"\nConcluído! {movidos} arquivo(s) organizado(s).")


# Programa principal
print("=== Organizador de Downloads ===\n")

pasta = input("Caminho da pasta a organizar: ")
confirmacao = input(f"\nIsso vai mover os arquivos de '{pasta}'. Confirmar? (s/n): ")

if confirmacao.lower() == "s":
    organizar_pasta(pasta)
else:
    print("Operação cancelada.")