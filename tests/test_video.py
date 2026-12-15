"""Validación de los algoritmos y del máster."""
import json
import subprocess
import pytest
from PIL import ImageChops
from src.busqueda import render as r
from src.busqueda.algoritmos import DATOS, binaria, lineal, ordenar


@pytest.mark.parametrize('x,n,ok', [(500,1,True),(777,8,True),(1000,10,True),(1001,10,False)])
def test_busqueda(x,n,ok):
    """Contrasta objetivo x con n consultas y el indicador ok. No devuelve valor."""
    hallado, pasos = binaria(x)
    assert (hallado,len(pasos)) == (ok,n)
    assert all(m == (l+h)//2 for l,m,h in pasos)
    assert lineal(x) == min(x,1000)


@pytest.mark.parametrize('modo,n',[('merge',49),('quick',47)])
def test_orden(modo,n):
    """Comprueba n cotejos del modo dado y cada permutación contra sorted. Sin retorno."""
    h = ordenar(modo)
    assert len(DATOS)==16 and h[0][0]==DATOS
    assert sum(bool(par) for _,par in h)==n
    assert all(sorted(a)==sorted(DATOS) for a,_ in h)
    assert list(h[-1][0])==sorted(DATOS)
    for a in ([],[1],[3,1,3,2,1],list(range(16))[::-1]):
        assert list(ordenar(modo,a)[-1][0])==sorted(a)


def test_master():
    """Lee el archivo sin parámetros y exige formato, cuadros y audio. Sin retorno."""
    v,a = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams',
                    '-of','json',r.VIDEO]))['streams']
    assert (v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==(1080,1920,'30/1','1350')
    assert (v['codec_name'],a['codec_name'])==('h264','aac')
    assert float(v['duration'])==float(a['duration'])==45


def test_apertura():
    """Comprueba sin parámetros el movimiento de la mitad izquierda desde el inicio. Sin retorno."""
    region = (170,565,440,660)
    assert ImageChops.difference(r.cuadro(0).crop(region),r.cuadro(1).crop(region)).getbbox()


def test_rotulos(monkeypatch):
    """Usa monkeypatch para registrar los textos de cada cuadro, incluidos los fijos. Sin retorno."""
    vistos = []
    def registrar(im,y,s,*args,**kwargs):
        """Guarda s y delega imagen, altura y estilo al dibujante original. No devuelve valor."""
        vistos.append(str(s))
        original(im,y,s,*args,**kwargs)
    original = r.texto
    monkeypatch.setattr(r,'texto',registrar)
    for final in (False,True):
        vistos.clear()
        r.fondo(final)
        assert ('¡Suscríbete!' in vistos)==final
        assert 'inspirado en' not in ' '.join(vistos).lower()
    for i in range(1350):
        vistos.clear()
        assert (r.cuadro(i) is r.FINAL)==(i>=1260)
        assert 'inspirado en' not in ' '.join(vistos).lower()
        assert (r.CODIGO in vistos)==(600<=i<720)
        if i==900:
            assert {'49','47','En estos 16 números'} <= set(vistos)
        if i in (120,290,1139,1199):
            assert {120:'1 comparación',290:'8 comparaciones',1139:'10 comparaciones',
                    1199:'10 comparaciones'}[i] in vistos
