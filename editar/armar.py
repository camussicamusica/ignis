# Arma ../index.html a partir de fuente.html y focos.json. Correr desde esta carpeta.
open('../index.html','w').write(open('fuente.html').read().replace('/*FOCOS*/',open('focos.json').read()))
