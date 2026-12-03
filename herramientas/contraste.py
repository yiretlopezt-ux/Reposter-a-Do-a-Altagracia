def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def ratio(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
T='#2b2118';TS='#5b4a3a';P='#a81e4d';PO='#7d1639';A='#7a4e00';F='#fff8f0';S='#ffffff';SA='#f3e6d8'
pares=[
("Texto general (body, títulos)","--color-texto",T,"--color-fondo",F,"4.5","Cuerpo"),
("Texto sobre tarjetas, cabecera","--color-texto",T,"--color-superficie",S,"4.5","Marca, títulos de tarjeta"),
("Título de portada","--color-texto",T,"--color-superficie-alt",SA,"4.5","h1 portada"),
("Texto suave sobre fondo","--color-texto-suave",TS,"--color-fondo",F,"4.5","Párrafos del aviso/portada"),
("Texto suave sobre superficie","--color-texto-suave",TS,"--color-superficie",S,"4.5","Navegación, tarjeta__texto"),
("Texto suave sobre superficie alt","--color-texto-suave",TS,"--color-superficie-alt",SA,"4.5","portada__texto, aviso__texto"),
("Precio","--color-primario",P,"--color-superficie",S,"4.5","tarjeta__precio"),
("Botón secundario","--color-primario",P,"--color-superficie-alt",SA,"4.5","boton--secundario"),
("Etiqueta de portada","--color-acento",A,"--color-superficie-alt",SA,"4.5","portada__etiqueta"),
("Botón primario / salto / inicial","--color-superficie",S,"--color-primario",P,"4.5","boton, marca__inicial"),
("Botón primario (hover)","--color-superficie",S,"--color-primario-oscuro",PO,"4.5","boton:hover"),
("Navegación (hover)","--color-primario-oscuro",PO,"--color-superficie-alt",SA,"4.5","navegacion__enlace:hover"),
("Pie de página","--color-fondo",F,"--color-texto",T,"4.5","pie"),
("Foco visible (no texto)","--color-primario",P,"--color-fondo",F,"3","outline 3px"),
("Borde de tarjeta (no texto)","--color-borde",'#d9c7b4',"--color-superficie",S,"3","decorativo")]
import json
for p in pares:
    r=ratio(p[2],p[4]); print(f"{p[0]:38} {p[2]} / {p[4]}  {r:.2f}  min {p[5]}  {'OK' if r>=float(p[5]) else 'FALLA'}")
