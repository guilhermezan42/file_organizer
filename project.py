import argparse
from pathlib import Path

IGNORED_EXTENSIONS = {".py"}

def main():

    directory_path = parse_args()
    try:
        validated_directory = get_valid_directory(directory_path)
    except (ValueError, NotADirectoryError) as e:
        raise SystemExit(e)
    files = scan_files(validated_directory)
    grouped_files = group_files_by_extension(files)
    print(organize_files(validated_directory, grouped_files) )


def parse_args() -> str:
    parser = argparse.ArgumentParser(prog="File Organizer", description="CLI Program to organize files by extension")
    parser.add_argument("directory_path", help=f"Directory path to organize, home path: {Path.home()} ") #? validar se está vazio required arg
    args = parser.parse_args()

    return args.directory_path


def get_valid_directory(path:str|Path ) -> Path:

    path = Path(path)
    path = path.resolve()

    if path == Path.home():
        raise ValueError("Refusing to organize home directory")
    if path == Path("/"):
        raise ValueError("Refusing to organize root directory")
    if not path.exists():
        raise ValueError("Path does not exist")
    if not path.is_dir():
        raise NotADirectoryError("Path is not a directory")
    if not any(x.is_file() for x in path.iterdir()):
        raise ValueError("Directory has no files to organize")    

    return path


def scan_files(path: Path) -> list[Path]:
    files = [x for x in path.iterdir() if x.is_file() and not x.name.startswith(".")]
    return files
    

def group_files_by_extension(files:list[Path]) -> dict[str,list[Path]]:
    #? Group files by extension
    grouped_files = {}

    for file in files:
        extension = file.suffix.lower() or "no-extension"
        if extension not in grouped_files:
            grouped_files[extension] = []
        grouped_files[extension].append(file)
    
    return grouped_files

    # {py : [oi.py, teste.py]}
def organize_files(path:Path, grouped_files:dict[str,list[Path]]) -> str:
    #? Cria as pastas por extensão e move os arquivos para sua respectiva pasta

    report = ""

    for ext, files_list in grouped_files.items():
        if ext in IGNORED_EXTENSIONS: continue
        folder_name = f"{ext.lstrip('.')}-files"
        destination = path / folder_name
        if not destination.exists():
            report += f"Directory {destination.name} created \n"
        destination.mkdir(exist_ok=True)
        for file in files_list:
            new_path = destination / file.name
            file.rename(new_path)
            report += f"Moved {file.name} --> {destination.name} \n"
        report += "\n"
    return report


if __name__ == "__main__":
    main()


"""
^ Smart file organizer 
^ input: CLI python main.py pasta_que_quero_organizar (possíveis flags)
^ output: relatório do que foi mexido
^ Edge cases: 1. pasta_não existe, path errado 2. Pasta vazia (não tem o que organizar)
^ Implementação: 0. Parse and validate the arguments
^ 1. Scan/ Ler arquivos dentro da pasta, 
^ 2. agrupar arquivos com a mesma extensão: 1. 
^ 3. criar pasta para arquivos com a mesma extensão 
^ 4. mover arquivos para a pasta com a sua extensão 
^ 5. gerar relatório
"""