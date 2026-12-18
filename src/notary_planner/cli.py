import argparse, json, sys
from .core import analyze, chart_svg, demo_data
from .server import serve
TITLES={"en":"ARA 1530 — Notary Document Planner (demo, 2026-12-18)","pt":"ARA 1530 — Planejador de Documentos de Cartório (demo, 2026-12-18)","es":"ARA 1530 — Planificador de Documentos Notariales (demo, 2026-12-18)"}
def show(s,lang="en"):
    print(TITLES.get(lang,TITLES["en"]))
    for i in s["items"]: print(f"- {i['name']} · {i['detail']} [{i['status']}]")
    print(" · ".join(str(m["value"]) for m in s["metrics"])+f" · score {s['score']}/100")
    for w in s["warnings"]: print("! "+w)
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version","version"): print("ara1530 1.0.0"); return 0
    ap=argparse.ArgumentParser(prog="ara1530"); ap.add_argument("cmd",nargs="?",default="demo",choices=["demo","plan","grafico","serve"])
    ap.add_argument("arg",nargs="?"); ap.add_argument("--lang",default="en",choices=["en","pt","es"]); a=ap.parse_args(argv)
    if a.cmd=="demo": show(analyze(demo_data()),a.lang); return 0
    if a.cmd=="plan":
        if not a.arg: print("usage: ara1530 plan exemplo/documentos.json",file=sys.stderr); return 2
        with open(a.arg,encoding="utf-8") as f: show(analyze(json.load(f)),a.lang)
        return 0
    if a.cmd=="grafico":
        out=a.arg or "assets/grafico.svg"; open(out,"w",encoding="utf-8").write(chart_svg()); print("wrote",out); return 0
    if a.cmd=="serve": serve(); return 0
    return 2
