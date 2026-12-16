
import json,sys
from . import __version__
from .core import analisar,demo,formatar,grafico_svg
from .server import serve
AJUDA="""ARA 277 · Pequenos Negócios em Rede
Uso: ara277 demo | analisar <arquivo.json> | grafico [saida.svg] | serve [--port N] | --version"""
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h","--help","ajuda"): print(AJUDA);return 0
    cmd=args[0]
    try:
        if cmd=="--version": print(f"ara277 {__version__}")
        elif cmd=="demo": print(formatar(demo()),end="")
        elif cmd=="analisar":
            if len(args)<2: print("uso: ara277 analisar <arquivo.json>",file=sys.stderr);return 2
            with open(args[1],encoding="utf-8") as f: print(formatar(analisar(json.load(f))),end="")
        elif cmd=="grafico":
            destino=args[1] if len(args)>1 else "assets/grafico.svg"
            with open(destino,"w",encoding="utf-8",newline="\n") as f: f.write(grafico_svg())
            print(f"gráfico escrito em {destino}")
        elif cmd=="serve":
            porta=2770
            if "--port" in args: porta=int(args[args.index("--port")+1])
            serve(porta)
        else: print(f"comando desconhecido: {cmd}\n{AJUDA}",file=sys.stderr);return 2
    except (OSError,ValueError,json.JSONDecodeError) as e:
        print(f"erro: {e}",file=sys.stderr);return 1
    return 0
