 
import json
import uuid
import os 
from pathlib import Path
from typing import List,Tuple



PASTA=Path(__file__).resolve().parent/"fichas" 


campos=("level","vigor","dexterity","insight","willpower","dice")

Attrs=tuple[int,...]

def _path(id_: str) -> Path:
    return PASTA / f"{id_}.json" 



def new_id() -> str:
    #impede de sobrescrever arquivos com nome igual,cria um codigo de 8 digitos invez do nome do arquivo
    return uuid.uuid4().hex[:8]



def save_data(id_: str,name:str,attrs:Attrs)-> None:
    #cria a ficha com os 6 valores 
  
    if attrs is None or len(attrs) != len(campos):
        raise ValueError(f"attrs must have {len(campos)} : values{campos}")

    PASTA.mkdir(exist_ok=True)
    destino=_path(id_)
    # Escreve num arquivo temporário e só então troca pelo definitivo.
    # Assim, se o programa fechar no meio, a ficha antiga continua intacta.
    temporario=destino.with_suffix(".tmp")
    content={"id": id_,"nome":name,"attrs":dict(zip(campos,attrs))}
    temporario.write_text(
        json.dumps(content,ensure_ascii=False,indent=2),encoding="utf-8"
    )
    os.replace(temporario,destino)


def load_data(id_:str)-> Tuple[str,Attrs]:
    try:
        dados=json.loads(_path(id_).read_text(encoding="utf-8"))
        attrs=tuple(int(dados["attrs"][campo])for campo in campos)
    except FileNotFoundError:
        raise  ValueError(f"sheet '{id_}'not found ")from None
    except (json.JSONDecodeError,KeyError,TypeError,ValueError):
        raise ValueError(f"Sheet '{id}'is corrupted  ") from None
    return str(dados.get("nome,id_")), attrs 





def list_sheets () -> List [Tuple[str,str]]:
    "Devolve [(id, nome), ...] ordenado por nome. Ignora arquivos quebrados."
    fichas=[]
    for arg in PASTA.glob("*.json"):
        try:
            dados=json.loads(arg.read_text(encoding="utf-8"))
            fichas.append((arg.stem,str(dados.get("nome", arg.stem))))
        except(OSError,json.JSONDecodeError):
            continue
    return sorted(fichas,key=lambda f:f[1].lower())


def delete_sheet(id_:str) -> None:
    _path(id_).unlink(missing_ok=True)      


        











