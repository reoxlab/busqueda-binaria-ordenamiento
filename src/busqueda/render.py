"""Ejecutar desde la raíz con python3 -m src.busqueda.render."""
from functools import lru_cache
from pathlib import Path
import inspect
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .algoritmos import binaria, ordenar, lineal

ORO, BLANCO, VINO = '#CCA757', '#FFF9ED', '#80001E'
LUZ, GRIS, ROSA = '#FFDA83', '#C1BABB', '#E56379'
BASE = Image.new('RGB', (1080, 1920), '#131315')
LOGO = Image.open('assets/logo-v2.png').convert('RGB')
VIDEO = 'video/busqueda-binaria-ordenamiento-9x16-v100.mp4'
TRAZAS = [ordenar(m) for m in ('merge', 'quick')]
CODIGO = next(s.strip() for s in inspect.getsource(binaria).splitlines() if 'mid =' in s)


@lru_cache(None)
def fuente(tam, peso):
    """Carga Montserrat de Magi con tamaño en píxeles y peso variable y devuelve la fuente."""
    f = ImageFont.truetype(str(Path.home()/'.fonts/Montserrat-Variable.ttf'), tam)
    f.set_variation_by_axes([peso])
    return f


@lru_cache(1800)
def rotulo(s, tam, color, peso, ancho):
    """Rasteriza s con tamaño, color y peso dados y devuelve una capa ajustada al ancho en px."""
    f = fuente(tam, peso)
    while f.getlength(s) > ancho:
        tam -= 1
        f = fuente(tam, peso)
    capa = Image.new('RGBA', (int(f.getlength(s))+12, tam*2))
    ImageDraw.Draw(capa).text((6, tam), s, color, font=f, anchor='lm')
    return capa


def texto(im, y, s, tam, color=BLANCO, x=510, peso=700, ancho=885):
    """Pega s en im centrado en x,y con estilo y ancho máximo indicados. No devuelve valor."""
    c = rotulo(str(s), tam, color, peso, ancho)
    im.paste(c, (x-c.width//2, y-c.height//2), c)


def fondo(final):
    """Devuelve el fondo estático con marca y pastilla. El parámetro final activa la tarjeta."""
    im = Image.new('RGB', BASE.size, VINO) if final else BASE.copy()
    d = ImageDraw.Draw(im)
    if not final:
        for y in range(245, 1920, 38):
            for x in range(16, 1080, 38):
                d.ellipse((x,y,x+2,y+2), '#30272B')
        d.line((75,238,945,238), '#57432C', 2)
    im.paste(LOGO.resize((108,108)), (321,12))
    texto(im,66,'REOX LAB',46,LUZ,569,800)
    d.rounded_rectangle((299,134,721,201),34,'#34252A',ORO,2)
    texto(im,166,'Simulado con Python',31)
    if final:
        im.paste(LOGO.resize((420,420)), (300,425))
        texto(im,975,'¡Suscríbete!',115,ORO, peso=850)
        texto(im,1135,'Ciencia y tecnología sin humo',52)
        texto(im,1310,'@reoxlab',66,ORO)
    return im


NORMAL, FINAL = fondo(False), fondo(True)


def buscar(im, t):
    """Dibuja en im la búsqueda al segundo t. Cada fila amplía el intervalo restante. Sin retorno."""
    d = ImageDraw.Draw(im)
    x, inicio, dur = ((1000,0,3) if t<3 else (500,3,2) if t<5 else
                     (777,5,5) if t<10 else (1000,36,2) if t<38 else (1001,38,2))
    ok, pasos = binaria(x)
    n = len(pasos)
    avance = min(n-.001, (t-inicio)*n/(dur*(.48 if t>=36 else .77))+.18)
    k = int(avance)
    titulo = (f'¿Buscar el 1000 entre 1.000 números en {n} pasos?' if t<3 else
              'Búsqueda lineal' if t>=40 else f'¿Dónde está el {x}?')
    texto(im,337,titulo,78,ancho=965)
    if t>=40:
        texto(im,500,'Se revisa un número a la vez.',46,GRIS)
        total = lineal(x)
        for j in range(total):
            a,b = 101+j%40*21, 640+j//40*23
            d.rounded_rectangle((a,b,a+14,b+16),3,ORO if j<(t-40)*740 else '#44393B')
        texto(im,1370,f'Hasta {total:,}'.replace(',','.'),93,LUZ)
        texto(im,1490,'comparaciones',55)
        return
    texto(im,475,'Se parte el intervalo por la mitad.',45,GRIS)
    for i,(lo,mid,hi) in enumerate(pasos[:k+1]):
        y = 610+i*74
        activo = i==k
        fase = min(1,(avance-i)*1.5)
        gap = int(22*fase)
        for j in range(32):
            a = 204+j*19+(-gap if j<16 else gap)
            b = y-int(18*fase) if j<16 else y
            queda = (j<16)==(x<mid)
            if lo!=hi:
                d.rounded_rectangle((a,b,a+14,b+38),5,
                    (ORO if queda else '#623044') if activo else ('#76603A' if queda else '#38272F'))
        d.rounded_rectangle((452,y-10,565,y+46),14,LUZ if activo else '#453940')
        texto(im,y+16,mid,33,'#191518' if activo else BLANCO)
        if lo!=hi:
            texto(im,y+12,lo,29,GRIS,115)
            texto(im,y+12,hi,29,GRIS,905)
    if n==1:
        texto(im,935,'500',180,LUZ)
        texto(im,1110,'El primer punto medio',51)
    texto(im,1415,f'{k+1} '+('comparación' if k==0 else 'comparaciones'),76,LUZ)
    texto(im,1530,('Encontrado' if ok else 'Ausente') if k==n-1 else 'Se conserva una mitad',45)


def barras(im, t):
    """Dibuja ambas trazas en im al segundo t con escala común y resaltado por comparación. Sin retorno."""
    d = ImageDraw.Draw(im)
    codigo = 20<=t<24
    if not codigo:
        texto(im,322,'Divide y vencerás' if t<24 else 'En estos 16 números',73)
    if not codigo:
        texto(im,423,
          'Comparaciones' if t<24 else 'Quicksort con pivote central',43,GRIS)
    progreso = min(1,(t-10)/9 if t<20 else (t-20)/9)
    for z,h in enumerate(TRAZAS):
        y = 548+z*510
        color = (LUZ,ROSA)[z]
        j = int(progreso*(len(h)-1))
        valores, par = h[j]
        texto(im,y,('Merge sort','Quicksort')[z],56,BLANCO,298)
        texto(im,y,min(j,len(h)-2),83,color,857,850)
        d.line((87,y+63,932,y+63),'#483C40',3)
        d.line((87,y+63,87+int(845*progreso),y+63),color,4)
        for i,v in enumerate(valores):
            a,b = 88+i*53,y+385
            c = BLANCO if i in par else color
            d.rounded_rectangle((a,b-16*v,a+41,b),7,c)
            texto(im,b+30,v,27,c,a+21)
    if codigo:
        d.rounded_rectangle((53,260,967,493),28,'#300F1B',ORO,3)
        texto(im,314,'BÚSQUEDA BINARIA',28,LUZ)
        texto(im,412,CODIGO,61)
    texto(im,1549,('Merge sort divide en mitades' if t<15 else 'Quicksort usa un pivote' if t<20 else 'Mitades frente a pivote' if t<24 else
          'Comparaciones' if t<32 else 'Comparaciones · Mismo orden'),44,BLANCO)


def cuadro(i):
    """Devuelve el fotograma RGB de índice i a 30 fotogramas por segundo, desde cero."""
    if i>=1260:
        return FINAL
    im = NORMAL.copy()
    t = i/30
    if t<10 or t>=36:
        buscar(im,t)
    else:
        barras(im,t)
    return im


def musica():
    """Sintetiza música original CC0 1.0 sin parámetros y escribe 45 s mono a 48 kHz. Sin retorno."""
    sr = 48000
    a = np.zeros(sr*45)
    rng = np.random.default_rng(42)
    for i in range(180):
        s = i*12000
        t = np.arange(min(96000,len(a)-s))/sr
        raiz = [50,46,53,48][i//8%4]
        nota = raiz+12+[0,7,12,15 if raiz in (50,48) else 16,7,12,19,7][i%8]
        p = 2*np.pi*440*2**((nota-69)/12)*t
        v = (.32*np.sin(p)+.07*np.sin(2.003*p))*np.exp(-5*t)
        if i%4==0:
            v += .48*np.sin(2*np.pi*440*2**((raiz-81)/12)*t)*np.exp(-2.6*t)
        if i%2==0:
            v += .37*np.sin(2*np.pi*(54*t-2*np.exp(-40*t)))*np.exp(-17*t)
        else:
            v += .06*rng.normal(size=len(t))*np.exp(-46*t)
        a[s:s+len(t)] += v*(1-np.exp(-320*t))
    a[-sr:] *= np.linspace(1,0,sr)
    a *= min(.1/np.sqrt(np.mean(a*a)),.88/np.max(abs(a)))
    with wave.open('/tmp/reox-binaria.wav','wb') as w:
        w.setparams((1,2,sr,0,'NONE',''))
        w.writeframes((a*32767).astype('<i2').tobytes())


if __name__ == '__main__':
    musica()
    with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
            '-s','1080x1920','-r','30','-i','-','-i','/tmp/reox-binaria.wav','-c:v','libx264',
            '-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',
            '-movflags','+faststart',VIDEO],stdin=subprocess.PIPE) as p:
        for i in range(1350):
            p.stdin.write(cuadro(i).tobytes())
    if p.returncode:
        raise SystemExit(p.returncode)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','30','-i',VIDEO,'-frames:v','1',
                    VIDEO.replace('9x16-v100.mp4','portada.png')],check=True)
