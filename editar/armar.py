# Arma ../index.html con fuente.html, focos.json, en.json (traducción) y voz.json (duración de los audios). Correr desde esta carpeta.
import os
lee=lambda f:open(f).read() if os.path.exists(f) else '{}'
s=open('fuente.html').read()
for k,f in (('FOCOS','focos.json'),('EN','en.json'),('VOZ','voz.json')):s=s.replace('/*%s*/'%k,lee(f).strip())
open('../index.html','w').write(s)
