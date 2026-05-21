import argparse
from pathlib import Path

def main():
    directory_path = parse_args()
    validated_directory = get_valid_directory(directory_path)
    files = get_files(validated_directory)
    grouped_files = group_files(files)
    organize_files(validated_directory, grouped_files) 


def get_files(path: Path) -> list[str]:
    files = [x.name for x in path.iterdir() if x.is_file()]
    return files
    

def group_files(files:list) -> list:
    #? Group files by extension
    grouped_files = {}

    for file in files:
        extension = file.split('.')[-1]
        if extension not in grouped_files.keys():
            grouped_files[extension] = []
        grouped_files[extension].append(file)
    
    return grouped_files
    # {py : [oi.py, teste.py]}
def organize_files(path:Path, grouped_files:dict[str,list[str]]) -> None:
    for ext in  grouped_files.keys():
        path = path/ext
        print(path)
        path.mkdir(exist_ok=True)

def parse_args() -> str:
    parser = argparse.ArgumentParser(prog="File Organizer", description="CLI Program to organize files by extension")
    parser.add_argument("directory_path", help="Directory path to organize") #? validar se está vazio required arg
    #todo parser.add_argument("--home", '-h', action=)
    args = parser.parse_args()
    return args.directory_path

def get_valid_directory(path: str | Path) -> Path:

    path = Path(path)
    if not path.exists():
        raise ValueError("Path does not exist")
    if not path.is_dir():
        raise NotADirectoryError("Path is not a directory")
    if not any(x.is_file() for x in path.iterdir()):
        raise ValueError("Directory has no files to organize")    

    return path.resolve()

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