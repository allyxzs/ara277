
import json,os,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from pequenos_negocios.core import analisar,demo,demo_dados,formatar,grafico_svg,mascarar,pontuar_par
from pequenos_negocios.server import criar_servidor
class Nucleo(unittest.TestCase):
    def test_demo_deterministica(self):
        self.assertEqual(demo(),demo());self.assertEqual(formatar(demo()),formatar(demo()))
        self.assertEqual(demo()["resumo"]["negocios"],6)
        self.assertEqual(demo()["resumo"]["pares_avaliados"],15)
    def test_melhor_parceria_tem_troca(self):
        top=demo()["melhores_parcerias"][0]
        self.assertGreaterEqual(top["nota"],80)
        self.assertTrue(any("oferece" in m for m in top["motivos"]))
    def test_mesma_categoria_pontua_menos(self):
        a={"nome":"A","categoria":"loja","bairro":"Centro","publico":"famílias","alcance":100,"oferece":"vitrine","procura":"flores"}
        b=dict(a,nome="B");c=dict(a,nome="C",categoria="flores",oferece="flores",procura="vitrine")
        self.assertLess(pontuar_par(a,b)[0],pontuar_par(a,c)[0])
    def test_mascara_segredo(self):
        dados=demo_dados();dados["negocios"][0]["token"]="abc123segredo"
        dados["negocios"][0]["oferece"]="vitrine token=abc123segredo"
        texto=json.dumps(analisar(dados),ensure_ascii=False)
        self.assertNotIn("abc123segredo",texto);self.assertIn("••••",texto)
        self.assertNotIn("xyz",mascarar("senha=xyz"))
    def test_exige_dois_negocios(self):
        with self.assertRaises(ValueError): analisar({"negocios":[{"nome":"Só um"}]})
    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(),grafico_svg());self.assertIn("Melhores parcerias",grafico_svg())
    def test_plano_e_alertas(self):
        r=analisar({"negocios":[{"nome":"A","categoria":"x","bairro":"B","alcance":10},
                                {"nome":"C","categoria":"y","bairro":"B","alcance":10,"oferece":"vitrine","procura":"flores"}]})
        self.assertEqual(len(r["plano_divulgacao"]),1);self.assertTrue(r["alertas"])
class Servidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv=criar_servidor(0);cls.porta=cls.srv.server_address[1]
        cls.t=threading.Thread(target=cls.srv.serve_forever,daemon=True);cls.t.start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def get(self,rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}",timeout=5) as r: return r.status,r.read().decode()
    def test_health_demo_pagina(self):
        self.assertEqual(json.loads(self.get("/api/health")[1]),{"ok":True,"agente":"ara277","porta":2770})
        self.assertEqual(json.loads(self.get("/api/demo")[1])["agente"],"ara277")
        self.assertIn("Vitrine do bairro",self.get("/")[1])
    def test_post(self):
        req=urllib.request.Request(f"http://127.0.0.1:{self.porta}/api/parcerias",
            data=json.dumps(demo_dados()).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=5) as r:
            self.assertEqual(json.loads(r.read())["resumo"]["negocios"],6)
if __name__=="__main__": unittest.main()
