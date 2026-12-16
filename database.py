import json
import uuid
import os 
from pathlib import Path
from typing import List,Tuple



FILE=Path(__file__).resolve().parent/"fichas" 

def _path(id_: str) -> Path:
    return FILE / f"{id_}.json" 


def _save(p: player_stats)-> None:
    FILE.mkdir(exist_ok=True)
    file_path=_path(p.id)
    # Escreve num arquivo temporário e só então troca pelo definitivo.
    # Assim, se o programa fechar no meio, a ficha antiga continua intacta.
    temporary=file_path.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(p.for_dict(),ensure_ascii=False,indent=2,Encoding="utf-8")
    )
    os.replace(temporary,file_path)


def load_data(id:str)-> player_stats:
    data=json.loads(_path( id_ ) .read_text(encoding="utf-8"))
    return player_stats.de_dict({**data,"id": id_ } )


def list_sheets() -> list [tuple[str,str]]:
    """Devolve [(id, name), ...] ordenado por name. Ignora arquivos quebrados."""
    sheets=[]
    for arg in FILE.glob("*.json"):
        try:
            data=json.loads(arg.read_text(encoding="utf-8"))
            sheets.append((arg.stem,str(data.get("name", arg.stem))))
        except(OSError,json.JSONDecodeError):
            continue
        return sorted(sheets,key=lambda f:f[1].lower())


def delete_sheet(id:str) -> None:
    _path(id_).unlink(missing_ok=True)      
        











