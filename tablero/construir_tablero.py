"""Construye el tablero de un solo archivo. Uso: python construir_tablero.py CARPETA_SALIDA"""
import json, re, shutil, sys
from pathlib import Path

aqui = Path(__file__).parent
salida = Path(sys.argv[1])
salida.mkdir(parents=True, exist_ok=True)
leer = lambda n: (aqui / n).read_text(encoding="utf-8")
datos = json.loads(leer("investing_ai_transparencia.json"))
js = leer("panel_fabrizio.js")
estilos = re.search(r"const ESTILOS = `(.*?)`;", js, re.S).group(1)
html = (leer("plantilla_fabrizio.html").replace("__ESTILOS__", estilos).replace("__JS__", js)
        .replace("__DATA__", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")))
(salida / "index.html").write_text(html, encoding="utf-8", newline="\n")
shutil.copy(aqui / "investing_ai_transparencia.json", salida)
print("Tablero construido en", salida / "index.html")
