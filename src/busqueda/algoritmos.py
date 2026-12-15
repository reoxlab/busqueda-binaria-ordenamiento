"""Una comparación equivale a consultar el orden relativo de dos enteros."""
DATOS = (12, 5, 15, 2, 9, 14, 4, 11, 7, 1, 16, 6, 13, 3, 10, 8)


def binaria(objetivo):
    """Busca objetivo en 1..1000 y devuelve hallazgo y ternas de límites y medio, inclusivos."""
    lo, hi = 1, 1000
    pasos = []
    while lo <= hi:
        mid = (lo + hi) // 2
        pasos.append((lo, mid, hi))
        diferencia = objetivo - mid
        if diferencia == 0:
            return True, pasos
        if diferencia < 0:
            hi = mid - 1
        else:
            lo = mid + 1
    return False, pasos


def lineal(objetivo):
    """Devuelve las comparaciones hasta hallar objetivo o agotar los mil enteros."""
    cuenta = 0
    for valor in range(1, 1001):
        cuenta += 1
        if valor == objetivo:
            break
    return cuenta


def ordenar(metodo, datos=DATOS):
    """Devuelve instantáneas con índices comparados. Cada posición tras la inicial suma un cotejo."""
    a = list(datos)
    historia = [(tuple(a), ())]

    def comparar(i, j):
        """Registra los índices i y j y devuelve si el primero precede o iguala al segundo."""
        historia.append((tuple(a), (i, j)))
        return a[i] <= a[j]

    def dividir(l, r):
        """Ordena el intervalo [l,r) en sitio sin devolver valor. Se omite el pivote al comparar."""
        if r-l < 2:
            return
        m = (l+r)//2
        if metodo == 'merge':
            dividir(l, m)
            dividir(m, r)
            while l < m < r:
                if not comparar(l, m):
                    a.insert(l, a.pop(m))
                    m += 1
                l += 1
        elif metodo == 'quick':
            p = m
            i = l
            for j in range(l, r):
                if j != p and comparar(j, p):
                    if i == p:
                        p = j
                    a[i], a[j] = a[j], a[i]
                    i += 1
            a[i], a[p] = a[p], a[i]
            dividir(l, i)
            dividir(i+1, r)
        else:
            raise ValueError(metodo)

    dividir(0, len(a))
    historia.append((tuple(a), ()))
    return historia


if __name__ == '__main__':
    for x in (500, 777, 1000, 1001):
        ok, pasos = binaria(x)
        print(x, ok, len(pasos), pasos, lineal(x))
    for nombre in ('merge', 'quick'):
        h = ordenar(nombre)
        print(nombre, len(h)-2, h[-1])
