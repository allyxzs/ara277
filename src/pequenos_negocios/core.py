
"""Núcleo do ARA 277: parcerias locais e divulgação mútua, 100% offline."""
import re, unicodedata
from collections import Counter
DATA_REF="2026-12-16"
CAMPOS_SEGREDO={"token","segredo","senha","api_key","apikey","chave","credencial"}
def mascarar(texto):
    s=str(texto)
    s=re.sub(r"(?i)\b(token|segredo|senha|api[_-]?key|chave)\s*[:=]\s*\S+",r"\1=••••",s)
    s=re.sub(r"\b[A-Za-z0-9_\-]{24,}\b","••••",s)
    return s
def _norm(s):
    s=unicodedata.normalize("NFKD",str(s).lower())
    return "".join(c for c in s if not unicodedata.combining(c)).strip()
def _tokens(s): return {t for t in re.split(r"[^a-z0-9]+",_norm(s)) if len(t)>2}
def _limpar_negocio(n):
    if not isinstance(n,dict) or not str(n.get("nome","")).strip():
        raise ValueError("cada negócio precisa de um nome")
    out={}
    for k,v in n.items():
        if _norm(k) in CAMPOS_SEGREDO: out[k]="••••"
        elif isinstance(v,str): out[k]=mascarar(v)
        else: out[k]=v
    out.setdefault("categoria","geral");out.setdefault("bairro","—")
    out.setdefault("publico","");out.setdefault("oferece","");out.setdefault("procura","")
    try: out["alcance"]=max(0,int(n.get("alcance",0)))
    except (TypeError,ValueError): out["alcance"]=0
    return out
def pontuar_par(a,b):
    pontos=0;motivos=[]
    if _norm(a["categoria"])!=_norm(b["categoria"]):
        pontos+=25;motivos.append("categorias complementares")
    else: motivos.append("mesma categoria (concorrência direta)")
    if _norm(a["bairro"])==_norm(b["bairro"]):
        pontos+=25;motivos.append("mesmo bairro")
    troca=0
    if _tokens(a["oferece"]) & _tokens(b["procura"]): troca+=20;motivos.append(f"{a['nome']} oferece o que {b['nome']} procura")
    if _tokens(b["oferece"]) & _tokens(a["procura"]): troca+=20;motivos.append(f"{b['nome']} oferece o que {a['nome']} procura")
    pontos+=troca
    if _tokens(a["publico"]) & _tokens(b["publico"]):
        pontos+=15;motivos.append("público em comum")
    maior=max(a["alcance"],b["alcance"],1);menor=min(a["alcance"],b["alcance"])
    equilibrio=round(15*menor/maior)
    pontos+=equilibrio
    if equilibrio>=10: motivos.append("alcances equilibrados")
    return min(100,pontos),motivos
def analisar(dados):
    if isinstance(dados,dict): lista=dados.get("negocios",[])
    else: lista=dados
    if not isinstance(lista,list) or len(lista)<2:
        raise ValueError("informe ao menos 2 negócios em 'negocios'")
    negocios=[_limpar_negocio(n) for n in lista]
    pares=[]
    for i in range(len(negocios)):
        for j in range(i+1,len(negocios)):
            a,b=negocios[i],negocios[j];nota,motivos=pontuar_par(a,b)
            pares.append({"a":a["nome"],"b":b["nome"],"nota":nota,"motivos":motivos,
                          "alcance_combinado":a["alcance"]+b["alcance"]})
    pares.sort(key=lambda p:(-p["nota"],p["a"],p["b"]))
    vitrine=sorted(negocios,key=lambda n:(-n["alcance"],n["nome"]))
    categorias=Counter(n["categoria"] for n in negocios)
    bairros=Counter(n["bairro"] for n in negocios)
    plano=[]
    for idx,p in enumerate(pares[:4],1):
        plano.append({"rodada":idx,"acao":f"Semana {idx}: {p['a']} divulga {p['b']} na vitrine e no balcão; {p['b']} retribui na semana seguinte.",
                      "nota":p["nota"],"alcance_combinado":p["alcance_combinado"]})
    alertas=[]
    for n in negocios:
        if not str(n["oferece"]).strip() or not str(n["procura"]).strip():
            alertas.append(f"{n['nome']}: preencha 'oferece' e 'procura' para casar melhor.")
    for cat,qtd in categorias.items():
        if qtd>=3: alertas.append(f"Categoria '{cat}' com {qtd} negócios: priorize parcerias fora dela.")
    return {"agente":"ara277","data_referencia":DATA_REF,"negocios":vitrine,"pares":pares,
            "melhores_parcerias":pares[:5],"plano_divulgacao":plano,
            "resumo":{"negocios":len(negocios),"pares_avaliados":len(pares),
                      "bairros":len(bairros),"categorias":dict(sorted(categorias.items())),
                      "alcance_total":sum(n["alcance"] for n in negocios),
                      "melhor_nota":pares[0]["nota"] if pares else 0},
            "alertas":alertas}
def demo_dados():
    return {"negocios":[
      {"nome":"Padaria Trigo Bom","categoria":"alimentação","bairro":"Centro","publico":"famílias do bairro","alcance":620,"oferece":"vitrine no balcão e degustação","procura":"flores para mesas e fotos dos produtos"},
      {"nome":"Florista Pétala","categoria":"flores","bairro":"Centro","publico":"famílias e casais","alcance":340,"oferece":"flores para mesas","procura":"vitrine e degustação para clientes"},
      {"nome":"Foto Lume","categoria":"fotografia","bairro":"Centro","publico":"famílias e lojistas","alcance":410,"oferece":"fotos dos produtos","procura":"vitrine no balcão"},
      {"nome":"Papelaria Traço","categoria":"papelaria","bairro":"Vila Nova","publico":"estudantes e famílias","alcance":280,"oferece":"cartazes e embalagens","procura":"fotos dos produtos"},
      {"nome":"Café Aroma","categoria":"cafeteria","bairro":"Vila Nova","publico":"estudantes e trabalhadores","alcance":530,"oferece":"mesas para oficina e degustação","procura":"cartazes e flores para mesas"},
      {"nome":"Bike do Zé","categoria":"bicicletas","bairro":"Jardim Sul","publico":"trabalhadores e esportistas","alcance":300,"oferece":"revisão para entregadores","procura":"cartazes e vitrine"}]}
def demo(): return analisar(demo_dados())
def formatar(r):
    s=r["resumo"];linhas=[
      "ARA 277 · Pequenos Negócios em Rede — demo offline (dados fictícios)",
      f"Data de referência: {r['data_referencia']} · {s['negocios']} negócios · {s['pares_avaliados']} pares · {s['bairros']} bairros · alcance somado {s['alcance_total']}",
      "","Vitrine local (por alcance):"]
    for n in r["negocios"]:
        linhas.append(f"  - {n['nome']} ({n['categoria']}, {n['bairro']}) — alcance {n['alcance']}; oferece: {n['oferece']}; procura: {n['procura']}")
    linhas+=["","Melhores parcerias:"]
    for p in r["melhores_parcerias"]:
        linhas.append(f"  - {p['a']} × {p['b']}: {p['nota']}/100 — {'; '.join(p['motivos'])}")
    linhas+=["","Plano de divulgação mútua:"]
    for p in r["plano_divulgacao"]: linhas.append(f"  - {p['acao']}")
    if r["alertas"]:
        linhas+=["","Alertas:"]+[f"  - {a}" for a in r["alertas"]]
    return "\n".join(linhas)+"\n"
def grafico_svg(r=None):
    r=r or demo();pares=r["melhores_parcerias"]
    barras=""
    for i,p in enumerate(pares):
        y=92+i*64;larg=int(560*p["nota"]/100)
        barras+=(f'<text x="40" y="{y+22}" font-family="sans-serif" font-size="17" fill="#e6fff8">{p["a"]} × {p["b"]}</text>'
                 f'<rect x="40" y="{y+32}" width="560" height="20" rx="10" fill="#134e4a"/>'
                 f'<rect x="40" y="{y+32}" width="{larg}" height="20" rx="10" fill="{"#2dd4bf" if i%2==0 else "#f5b041"}"/>'
                 f'<text x="{52+larg}" y="{y+48}" font-family="sans-serif" font-size="16" fill="#f5b041">{p["nota"]}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{140+len(pares)*64}" viewBox="0 0 760 {140+len(pares)*64}">'
            '<rect width="100%" height="100%" rx="24" fill="#042022"/>'
            '<text x="40" y="52" font-family="sans-serif" font-size="26" font-weight="700" fill="#ffffff">Melhores parcerias locais</text>'
            '<text x="40" y="78" font-family="sans-serif" font-size="15" fill="#99f6e4">nota de 0 a 100 · demo fictícia do ARA 277</text>'
            f'{barras}</svg>\n')
