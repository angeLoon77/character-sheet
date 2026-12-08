 
import json

import os 
from pathlib import Path
from attributes import player_stats


PASTA=Path(__file__).resolve().parent/"fichas" 

def _caminho(id_: str) -> Path:
    return PASTA / f"{id_}.json" 


def _salvar(p: player_stats)-> None:
    PASTA.mkdir(exist_ok=True)
    destino=_caminho(p.id)
    # Escreve num arquivo temporário e só então troca pelo definitivo.
    # Assim, se o programa fechar no meio, a ficha antiga continua intacta.
    temporario=destino.with_suffix(".tmp")
    temporario.write_text(
        json.dumps(p.para_dict(),ensure_ascii=False,indent=2,Encoding="utf-8")
    )
    os.replace(temporario,destino)


def carregar(id:str)-> player_stats:
    dados=json.loads(_caminho( id_ ) .read_text(encoding="utf-8"))
    return player_stats.de_dict({**dados,"id": id_ } )


def listar () -> list [tuple[str,str]]:
    """Devolve [(id, nome), ...] ordenado por nome. Ignora arquivos quebrados."""
    fichas=[]
    for arg in PASTA.glob("*.json"):
        try:
            dados=json.loads(arg.read_text(encoding="utf-8"))
            fichas.append((arg.stem,str(dados.get("nome", arg.stem))))
        except(OSError,json.JSONDecodeError):
            continue
        return sorted(fichas,key=lambda f:f[1].lower())


def excluir(id:str) -> None:
    _caminho(id_).unlink(missing_ok=True)      
        











