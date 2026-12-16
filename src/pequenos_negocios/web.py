
PAGINA=r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 277 · Pequenos Negócios em Rede</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 15% 0,#0f766e55,transparent),radial-gradient(800px 500px at 90% 100%,#f59e0b33,transparent),#042022;color:#ecfdf5}
main{max-width:1180px;margin:auto;padding:28px 20px 48px}header{display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.logo{width:76px;height:76px;border-radius:22px;background:linear-gradient(135deg,#2dd4bf,#f5b041);display:grid;place-items:center;font-size:30px;font-weight:800;color:#042022}
h1{margin:0;font-size:clamp(28px,4vw,44px)}p.sub{color:#99f6e4;margin:6px 0 0}
nav{display:flex;gap:10px;flex-wrap:wrap;margin:24px 0}nav button{border:1px solid #2dd4bf66;background:#ffffff14;color:#ecfdf5;padding:10px 18px;border-radius:999px;cursor:pointer;font-weight:700}
nav button.ativo{background:#2dd4bf;color:#042022}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px}
.stat,.card{background:#ffffff12;border:1px solid #2dd4bf44;border-radius:22px;padding:20px;backdrop-filter:blur(10px)}
.stat b{font-size:42px;color:#2dd4bf;display:block}.stat:nth-child(even) b{color:#f5b041}
h2{margin:34px 0 14px}.vitrine{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.card{border-top:8px solid #2dd4bf}.card:nth-child(even){border-top-color:#f5b041}.card h3{margin:4px 0;font-size:23px}
.tag{display:inline-block;background:#f5b041;color:#042022;border-radius:999px;padding:3px 11px;font-weight:700;font-size:13px}
.mut{color:#a7f3d0}.nota{font-size:34px;font-weight:800;color:#f5b041}
textarea{width:100%;min-height:150px;border-radius:18px;border:1px solid #2dd4bf66;background:#022c2e;color:#ecfdf5;padding:16px}
.acao{background:#f5b041;border:0;border-radius:999px;padding:12px 22px;font-weight:800;cursor:pointer;margin-top:12px}
pre{white-space:pre-wrap;background:#022c2e;border-radius:18px;padding:18px;overflow:auto}
</style></head><body><main>
<header><div class="logo">277</div><div><h1>Pequenos Negócios em Rede</h1>
<p class="sub">Vitrine local, parcerias e divulgação mútua — tudo neste computador, sem nuvem.</p></div></header>
<nav><button class="ativo">Vitrine</button><button>Parcerias</button><button>Divulgação</button><button>Bairros</button></nav>
<section class="stats" id="stats"></section>
<h2>Vitrine do bairro</h2><section class="vitrine" id="vitrine"></section>
<h2>Parcerias recomendadas</h2><section class="vitrine" id="pares"></section>
<h2>Plano de divulgação mútua</h2><section id="plano"></section>
<h2>Analisar a sua rede</h2>
<p class="mut">Cole um JSON com <code>negocios</code> (nome, categoria, bairro, publico, alcance, oferece, procura). Segredos são mascarados.</p>
<textarea id="entrada" aria-label="JSON dos negócios"></textarea>
<button class="acao" id="analisar">Analisar parcerias</button><pre id="saida"></pre>
</main><script>
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function render(r){
 document.getElementById('stats').innerHTML=[[r.resumo.negocios,'negócios na vitrine'],[r.resumo.pares_avaliados,'pares avaliados'],[r.resumo.melhor_nota,'melhor nota'],[r.resumo.bairros,'bairros'],[r.resumo.alcance_total,'alcance somado']].map(x=>`<div class="stat"><b>${x[0]}</b>${x[1]}</div>`).join('');
 document.getElementById('vitrine').innerHTML=r.negocios.map(n=>`<article class="card"><span class="tag">${esc(n.categoria)} · ${esc(n.bairro)}</span><h3>${esc(n.nome)}</h3><p class="mut">Alcance ${n.alcance} · público: ${esc(n.publico)}</p><p><b>Oferece:</b> ${esc(n.oferece)}<br><b>Procura:</b> ${esc(n.procura)}</p></article>`).join('');
 document.getElementById('pares').innerHTML=r.melhores_parcerias.map(p=>`<article class="card"><div class="nota">${p.nota}/100</div><h3>${esc(p.a)} × ${esc(p.b)}</h3><p class="mut">${p.motivos.map(esc).join(' · ')}</p></article>`).join('');
 document.getElementById('plano').innerHTML=r.plano_divulgacao.map(p=>`<div class="card" style="margin-bottom:12px">${esc(p.acao)}</div>`).join('');
}
fetch('/api/demo').then(r=>r.json()).then(r=>{render(r);document.getElementById('entrada').value=JSON.stringify({negocios:r.negocios},null,2);});
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{document.querySelectorAll('nav button').forEach(x=>x.classList.remove('ativo'));b.classList.add('ativo');});
document.getElementById('analisar').onclick=async()=>{
 const resp=await fetch('/api/parcerias',{method:'POST',headers:{'Content-Type':'application/json'},body:document.getElementById('entrada').value});
 const r=await resp.json();document.getElementById('saida').textContent=JSON.stringify(r,null,2);if(resp.ok)render(r);};
</script></body></html>"""
