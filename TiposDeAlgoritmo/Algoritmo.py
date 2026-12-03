import tkinter as tk
from tkinter import messagebox
import requests
import threading
import random
import heapq
import math
from collections import deque

# Clave oficial del proyecto
KEY = "19c8a2e0-e6e3-11f1-89eb-f7e6ed8f6ce91a94c7e8-072d-4eaf-8c3f-ad766142db62"

# ─────────────────────────────── Paleta (tema claro) ──────────────────────────
C_BG = "#f4f0e8"
C_CARD = "#ffffff"
C_INK = "#1f2430"
C_MUTED = "#6b7280"
C_BORDER = "#e3dccd"
C_TRACK = "#ece6d9"
C_ACCENT_HOVER = "#394055"
C_SIDE = "#1f2430"
C_SIDE_HOVER = "#2a3042"
C_SIDE_ACTIVE = "#333b50"
C_SIDE_MUTED = "#9aa3b5"
C_OK = "#2e9d6b"
C_ERR = "#d9534f"
C_OK_BG = "#e4f5ec"
C_ERR_BG = "#fbe7e6"

FONT = "Segoe UI"

CATEGORIAS = {
    "NoInformados": ("#7c5cd6", "No informados",
                     "Explora sin conocer el problema: BFS, DFS, costo uniforme…"),
    "Informados":   ("#2e9d6b", "Informados",
                     "Se guía con heurísticas: A*, búsqueda voraz, IDA*…"),
    "Evolutivo":    ("#c98a0f", "Evolutivo",
                     "Inspirado en la evolución: población, cruce y mutación."),
    "NoAlgoritmo":  ("#d9534f", "No es un algoritmo",
                     "El texto no describe ninguno de los tipos anteriores."),
}

# ═════════════════════════════ CONTENIDO (módulo 1) ═══════════════════════════
INFO = {
    "NoInformados": {
        "color": "#7c5cd6",
        "nombre": "Búsqueda no informada",
        "lema": "Explora a ciegas, pero de forma sistemática.",
        "definicion": "También llamada búsqueda ciega. Recorre el espacio de estados sin saber "
                      "qué tan cerca está de la meta: solo conoce las reglas del problema "
                      "(estado inicial, acciones y prueba de meta).",
        "como": ["Expande nodos en un orden fijo.", "No usa heurísticas ni estimaciones.",
                 "Usa estructuras simples: cola, pila o prioridad por costo."],
        "ejemplos": ["BFS · búsqueda en anchura (cola)", "DFS · búsqueda en profundidad (pila)",
                     "Costo uniforme (Dijkstra)", "Profundización iterativa (IDS)"],
        "ventajas": ["Fáciles de implementar.", "BFS es completo y óptimo con costos iguales.",
                     "No necesitan diseñar una heurística."],
        "desventajas": ["Exploran muchos nodos innecesarios.", "Tiempo y memoria crecen de forma exponencial.",
                        "DFS puede dar caminos muy largos."],
        "usalo": "Cuando el espacio de búsqueda es pequeño o no existe una buena heurística.",
    },
    "Informados": {
        "color": "#2e9d6b",
        "nombre": "Búsqueda informada",
        "lema": "Usa una pista para ir directo a lo prometedor.",
        "definicion": "Usa una función heurística h(n) que estima qué tan lejos está cada estado "
                      "de la meta. Con esa pista prioriza los caminos más prometedores en lugar "
                      "de explorar todo.",
        "como": ["Evalúa cada nodo con g(n) y/o h(n).", "Expande primero el nodo con mejor valor.",
                 "Usa una cola de prioridad."],
        "ejemplos": ["Búsqueda voraz · f(n) = h(n)", "A* · f(n) = g(n) + h(n)",
                     "IDA* (A* con profundización iterativa)", "Escalada (hill climbing)"],
        "ventajas": ["Exploran muchos menos nodos.", "A* es óptimo si h es admisible.",
                     "Muy usados en rutas, juegos y robótica."],
        "desventajas": ["Requieren diseñar una buena heurística.", "A* puede consumir mucha memoria.",
                        "La voraz es rápida, pero no garantiza el óptimo."],
        "usalo": "Cuando puedes estimar la distancia a la meta (por ejemplo, distancia Manhattan).",
    },
    "Evolutivo": {
        "color": "#c98a0f",
        "nombre": "Algoritmos evolutivos",
        "lema": "Soluciones que mejoran generación tras generación.",
        "definicion": "Inspirados en la evolución biológica. Mantienen una población de soluciones "
                      "candidatas que mejora con cada generación mediante selección, cruce y mutación.",
        "como": ["Crea una población inicial al azar.", "Mide cada individuo con una función de aptitud.",
                 "Selecciona, cruza y muta para la siguiente generación."],
        "ejemplos": ["Algoritmo genético (GA)", "Estrategias evolutivas",
                     "Programación genética", "Evolución diferencial"],
        "ventajas": ["Sirven en problemas enormes o sin gradiente.", "Exploran muchas zonas a la vez.",
                     "La mutación ayuda a escapar de óptimos locales."],
        "desventajas": ["No garantizan el óptimo.", "Hay que ajustar población y tasa de mutación.",
                        "Evaluar muchas generaciones puede ser costoso."],
        "usalo": "Cuando hay demasiadas combinaciones para recorrerlas: horarios, rutas (TSP), diseño.",
    },
}

# ═════════════════════════════ PREGUNTAS (módulo 3) ═══════════════════════════
QUIZ = [
    {"p": "¿Qué caracteriza a los algoritmos de búsqueda NO informada?",
     "op": ["No usan una heurística: solo conocen las reglas del problema",
            "Usan una función heurística para estimar la distancia a la meta",
            "Trabajan con una población de soluciones",
            "Siempre encuentran la solución más rápido que los demás"],
     "ok": 0, "e": "Solo conocen el estado inicial, las acciones y la prueba de meta; no tienen pistas sobre qué tan cerca están."},
    {"p": "¿Qué algoritmo recorre el espacio de estados nivel por nivel usando una cola?",
     "op": ["DFS (búsqueda en profundidad)", "BFS (búsqueda en anchura)", "A*", "Algoritmo genético"],
     "ok": 1, "e": "BFS expande primero todos los nodos de un nivel antes de pasar al siguiente, gracias a una cola FIFO."},
    {"p": "¿Qué estructura de datos usa de forma natural la búsqueda en profundidad (DFS)?",
     "op": ["Una cola", "Una cola de prioridad", "Una pila", "Una tabla hash"],
     "ok": 2, "e": "DFS usa una pila (o la recursión): explora lo más profundo posible antes de retroceder."},
    {"p": "¿Qué función de evaluación usa el algoritmo A*?",
     "op": ["f(n) = h(n)", "f(n) = g(n)", "f(n) = g(n) + h(n)", "f(n) = g(n) − h(n)"],
     "ok": 2, "e": "A* suma el costo ya recorrido g(n) y la estimación restante h(n)."},
    {"p": "La búsqueda voraz (greedy) elige el siguiente nodo según…",
     "op": ["Solo el costo recorrido g(n)", "Solo la heurística h(n)", "La profundidad del nodo",
            "Un valor aleatorio"],
     "ok": 1, "e": "La voraz solo mira h(n): va hacia lo que parece más cerca de la meta, aunque no garantiza el camino óptimo."},
    {"p": "Una heurística admisible es aquella que…",
     "op": ["Nunca sobreestima el costo real hasta la meta", "Siempre da el costo exacto",
            "Siempre sobreestima el costo", "Es igual para todos los nodos"],
     "ok": 0, "e": "Si h nunca sobreestima el costo real, A* garantiza encontrar la solución óptima."},
    {"p": "En un algoritmo genético, ¿qué operador combina a dos padres para crear hijos?",
     "op": ["Mutación", "Selección", "Cruce (crossover)", "Elitismo"],
     "ok": 2, "e": "El cruce mezcla partes de dos soluciones padre para producir nuevas soluciones."},
    {"p": "¿Para qué sirve la mutación en un algoritmo evolutivo?",
     "op": ["Para eliminar a los peores individuos", "Para introducir diversidad y evitar óptimos locales",
            "Para calcular la aptitud", "Para detener el algoritmo"],
     "ok": 1, "e": "Pequeños cambios aleatorios mantienen la diversidad y evitan que la población se estanque."},
    {"p": "¿Qué mide la función de aptitud (fitness)?",
     "op": ["La velocidad del algoritmo", "El tamaño de la población",
            "Qué tan buena es una solución candidata", "El número de generaciones"],
     "ok": 2, "e": "La aptitud evalúa cada individuo; los más aptos tienen más probabilidad de reproducirse."},
    {"p": "¿Cuál de estos NO es un algoritmo de búsqueda informada?",
     "op": ["A*", "Búsqueda voraz", "IDA*", "Búsqueda en anchura (BFS)"],
     "ok": 3, "e": "BFS no usa ninguna heurística, por eso es no informada."},
]


# ═══════════════════════════ LÓGICA DE BÚSQUEDA (módulo 4) ════════════════════
def _vecinos(n, rows, cols, walls):
    r, c = n
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in walls:
            yield (nr, nc)


def _heur(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def _camino(parent, meta):
    ruta, n = [], meta
    while n is not None:
        ruta.append(n)
        n = parent[n]
    return ruta[::-1]


def buscar(alg, start, goal, walls, rows, cols):
    """Generador: emite ("front", n), ("visit", n) y al final ("done", camino|None)."""
    parent = {}
    visitados = set()

    if alg == "BFS":
        parent[start] = None
        cola = deque([start])
        while cola:
            n = cola.popleft()
            visitados.add(n)
            yield "visit", n
            if n == goal:
                yield "done", _camino(parent, goal)
                return
            for nb in _vecinos(n, rows, cols, walls):
                if nb not in parent:
                    parent[nb] = n
                    cola.append(nb)
                    yield "front", nb

    elif alg == "DFS":
        pila = [(start, None)]
        while pila:
            n, p = pila.pop()
            if n in visitados:
                continue
            visitados.add(n)
            parent[n] = p
            yield "visit", n
            if n == goal:
                yield "done", _camino(parent, goal)
                return
            for nb in reversed(list(_vecinos(n, rows, cols, walls))):
                if nb not in visitados:
                    pila.append((nb, n))
                    yield "front", nb

    elif alg == "CostoUniforme":
        parent[start] = None
        g = {start: 0}
        cnt = 0
        heap = [(0, cnt, start)]
        while heap:
            gc, _, n = heapq.heappop(heap)
            if n in visitados:
                continue
            visitados.add(n)
            yield "visit", n
            if n == goal:
                yield "done", _camino(parent, goal)
                return
            for nb in _vecinos(n, rows, cols, walls):
                ng = gc + 1
                if nb not in visitados and ng < g.get(nb, 1e9):
                    g[nb] = ng
                    parent[nb] = n
                    cnt += 1
                    heapq.heappush(heap, (ng, cnt, nb))
                    yield "front", nb

    elif alg == "Voraz":
        parent[start] = None
        cnt = 0
        heap = [(_heur(start, goal), cnt, start)]
        while heap:
            _, _, n = heapq.heappop(heap)
            if n in visitados:
                continue
            visitados.add(n)
            yield "visit", n
            if n == goal:
                yield "done", _camino(parent, goal)
                return
            for nb in _vecinos(n, rows, cols, walls):
                if nb not in parent:
                    parent[nb] = n
                    cnt += 1
                    heapq.heappush(heap, (_heur(nb, goal), cnt, nb))
                    yield "front", nb

    elif alg == "A*":
        parent[start] = None
        g = {start: 0}
        cnt = 0
        heap = [(_heur(start, goal), cnt, start)]
        while heap:
            _, _, n = heapq.heappop(heap)
            if n in visitados:
                continue
            visitados.add(n)
            yield "visit", n
            if n == goal:
                yield "done", _camino(parent, goal)
                return
            for nb in _vecinos(n, rows, cols, walls):
                ng = g[n] + 1
                if nb not in visitados and ng < g.get(nb, 1e9):
                    g[nb] = ng
                    parent[nb] = n
                    cnt += 1
                    heapq.heappush(heap, (ng + _heur(nb, goal), cnt, nb))
                    yield "front", nb

    yield "done", None


# ═══════════════════════════ ALGORITMO GENÉTICO (módulo 4) ════════════════════
def _ruta_a_camino(start, movs, rows, cols, walls):
    """Convierte una lista de movimientos en un camino válido (sin atravesar muros)."""
    camino = [start]
    r, c = start
    for dr, dc in movs:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in walls:
            r, c = nr, nc
            camino.append((r, c))
    return camino


def _fitness(camino, goal):
    """Fitness = cercanía a la meta ponderada por longitud. Menos distancia = mejor."""
    if not camino:
        return 0.0
    d = _heur(camino[-1], goal)
    return 1.0 / (1.0 + d * 0.5 + len(camino) * 0.01)


def genetico(start, goal, walls, rows, cols,
             poblacion=80, generaciones=250, tasa_mut=0.2, elite=6):
    """
    Generador: emite ("front", n), ("visit", n), ("gen", numero) y al final
    ("done", camino|None).
    """
    MOVS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    LARGO_GEN = 45

    def individuo_aleatorio():
        return [random.choice(MOVS) for _ in range(LARGO_GEN)]

    def evaluar(ind):
        cam = _ruta_a_camino(start, ind, rows, cols, walls)
        return _fitness(cam, goal), cam

    def torneo(poblacion_eval):
        a = random.choice(poblacion_eval)
        b = random.choice(poblacion_eval)
        return a if a[0] > b[0] else b

    def cruce(p1, p2):
        corte = random.randint(1, LARGO_GEN - 1)
        return p1[:corte] + p2[corte:]

    def mutar(ind):
        nuevo = list(ind)
        for i in range(len(nuevo)):
            if random.random() < tasa_mut / LARGO_GEN * 10:
                nuevo[i] = random.choice(MOVS)
        return nuevo

    # Población inicial
    pob = [individuo_aleatorio() for _ in range(poblacion)]
    mejor_camino_global = None
    mejor_fit_global = -1

    for gen in range(generaciones):
        evaluados = []
        for ind in pob:
            f, cam = evaluar(ind)
            evaluados.append((f, ind, cam))

        evaluados.sort(key=lambda x: -x[0])
        mejor_fit, mejor_ind, mejor_cam = evaluados[0]

        if mejor_fit > mejor_fit_global:
            mejor_fit_global = mejor_fit
            mejor_camino_global = mejor_cam

        # Emitir la mejor ruta de la generación como "frontera" para visualizar
        for celda in mejor_cam[1:-1]:
            yield "front", celda
        yield "gen", gen

        # ¿Llegamos a la meta?
        if mejor_cam and mejor_cam[-1] == goal:
            yield "done", mejor_cam
            return

        # ¿Estamos muy cerca? Terminar tras varias generaciones
        if gen > 40 and mejor_fit_global > 0.6:
            yield "done", mejor_camino_global
            return

        # Nueva generación
        nueva_pob = [ind for _, ind, _ in evaluados[:elite]]
        while len(nueva_pob) < poblacion:
            p1 = torneo(evaluados)[1]
            p2 = torneo(evaluados)[1]
            hijo = cruce(p1, p2)
            hijo = mutar(hijo)
            nueva_pob.append(hijo)
        pob = nueva_pob

    # Si no se alcanzó, devolvemos la mejor ruta encontrada
    if mejor_camino_global and mejor_camino_global[-1] == goal:
        yield "done", mejor_camino_global
    else:
        yield "done", None


# ═══════════════════════════════ COMPONENTES UI ═══════════════════════════════
def rounded_rect(canvas, x1, y1, x2, y2, r, **kw):
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return canvas.create_polygon(pts, smooth=True, **kw)


class PillButton(tk.Canvas):
    def __init__(self, parent, text, command, bg=C_BG, height=48, width=None):
        opts = {"width": width} if width else {}
        super().__init__(parent, height=height, bg=bg, highlightthickness=0, cursor="hand2", **opts)
        self.command, self.text, self.enabled, self.fill = command, text, True, C_INK
        self.bind("<Configure>", lambda e: self._draw())
        self.bind("<Enter>", lambda e: self._hover(C_ACCENT_HOVER))
        self.bind("<Leave>", lambda e: self._hover(C_INK))
        self.bind("<Button-1>", lambda e: self.enabled and self.command())

    def _draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        color = self.fill if self.enabled else "#c9c2b2"
        rounded_rect(self, 1, 1, w - 1, h - 1, h / 2 - 1, fill=color, outline=color)
        self.create_text(w / 2, h / 2, text=self.text, fill="#ffffff", font=(FONT, 11, "bold"))

    def _hover(self, color):
        if self.enabled:
            self.fill = color
            self._draw()

    def set_state(self, enabled, text):
        self.enabled, self.text = enabled, text
        self.config(cursor="hand2" if enabled else "arrow")
        self._draw()


class GhostButton(tk.Label):
    def __init__(self, parent, text, command):
        super().__init__(parent, text=text, font=(FONT, 10, "bold"), bg=C_CARD, fg=C_INK,
                         padx=14, pady=8, cursor="hand2",
                         highlightbackground=C_BORDER, highlightthickness=1)
        self.bind("<Button-1>", lambda e: command())
        self.bind("<Enter>", lambda e: self.config(bg=C_TRACK))
        self.bind("<Leave>", lambda e: self.config(bg=C_CARD))


class Chip(tk.Label):
    def __init__(self, parent, text, command):
        super().__init__(parent, text=text, font=(FONT, 10, "bold"), padx=16, pady=8,
                         cursor="hand2", highlightthickness=1)
        self.set_active(False)
        self.bind("<Button-1>", lambda e: command())

    def set_active(self, on, color=C_INK):
        if on:
            self.config(bg=color, fg="#ffffff", highlightbackground=color)
        else:
            self.config(bg=C_CARD, fg=C_INK, highlightbackground=C_BORDER)


class Bar(tk.Canvas):
    def __init__(self, parent, bg=C_CARD, height=10):
        super().__init__(parent, height=height, bg=bg, highlightthickness=0)
        self.cur, self.target, self.color = 0.0, 0.0, C_MUTED
        self.bind("<Configure>", lambda e: self._draw())

    def set(self, value, color, animate=True):
        self.target, self.color = max(0.0, min(100.0, value)), color
        if animate:
            self.cur = 0.0
            self._step()
        else:
            self.cur = self.target
            self._draw()

    def _step(self):
        diff = self.target - self.cur
        if abs(diff) < 0.4:
            self.cur = self.target
        else:
            self.cur += diff * 0.2
            self.after(16, self._step)
        self._draw()

    def _draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        rounded_rect(self, 0, 0, w, h, h / 2, fill=C_TRACK, outline=C_TRACK)
        fw = w * self.cur / 100
        if fw > h:
            rounded_rect(self, 0, 0, fw, h, h / 2, fill=self.color, outline=self.color)


def card(parent, bg=C_CARD):
    return tk.Frame(parent, bg=bg, highlightbackground=C_BORDER, highlightthickness=1)


def section_label(parent, text, pady=(0, 6)):
    tk.Label(parent, text=text, font=(FONT, 8, "bold"), bg=C_BG, fg=C_MUTED).pack(anchor="w", pady=pady)


# ─────────────── COMPONENTES NUEVOS DEL SIMULADOR (rediseño) ─────────────────
class FamilyChip(tk.Canvas):
    """Chip grande con icono circular, título y subtítulo, por familia de algoritmo."""
    def __init__(self, parent, icono, titulo, subtitulo, color, command, width=250, height=66):
        super().__init__(parent, width=width, height=height, bg=C_BG,
                         highlightthickness=0, cursor="hand2")
        self.icono, self.titulo, self.subtitulo = icono, titulo, subtitulo
        self.color, self.command = color, command
        self.activo = False
        self.bind("<Configure>", lambda e: self._draw())
        self.bind("<Button-1>", lambda e: self.command())
        self.bind("<Enter>", lambda e: self._draw(hover=True))
        self.bind("<Leave>", lambda e: self._draw(hover=False))

    def _draw(self, hover=False):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        if w <= 1:
            return
        fondo = self.color if self.activo else (C_TRACK if hover else C_CARD)
        borde = self.color if self.activo else C_BORDER
        rounded_rect(self, 1, 1, w - 1, h - 1, 14, fill=fondo, outline=borde, width=2)
        # icono circular a la izquierda
        cx, cy = 32, h / 2
        self.create_oval(cx - 18, cy - 18, cx + 18, cy + 18,
                         fill=self.color if not self.activo else "#ffffff", outline="")
        self.create_text(cx, cy, text=self.icono,
                         fill=self.color if not self.activo else self.color,
                         font=(FONT, 15, "bold"))
        # textos
        fg = "#ffffff" if self.activo else C_INK
        fg2 = "#f4f0e8" if self.activo else C_MUTED
        self.create_text(60, h / 2 - 11, text=self.titulo, anchor="w",
                         fill=fg, font=(FONT, 11, "bold"))
        self.create_text(60, h / 2 + 10, text=self.subtitulo, anchor="w",
                         fill=fg2, font=(FONT, 8))

    def set_active(self, on):
        self.activo = on
        self._draw()


class AlgoTab(tk.Canvas):
    """Pestaña minimalista con subrayado animado bajo el algoritmo activo."""
    def __init__(self, parent, texto, command):
        super().__init__(parent, height=34, bg=C_BG, highlightthickness=0, cursor="hand2")
        self.texto, self.command = texto, command
        self.activo = False
        self.color = C_INK
        self.bind("<Configure>", lambda e: self._draw())
        self.bind("<Button-1>", lambda e: self.command())

    def _draw(self):
        self.delete("all")
        w = self.winfo_width()
        if w <= 1:
            return
        color = self.color if self.activo else C_MUTED
        self.create_text(w / 2, 14, text=self.texto, fill=color,
                         font=(FONT, 10, "bold" if self.activo else "normal"))
        if self.activo:
            self.create_rectangle(6, 30, w - 6, 33, fill=self.color, outline="")

    def set_active(self, on, color=C_INK):
        self.activo = on
        self.color = color
        self._draw()


class GridCanvas(tk.Canvas):
    """Cuadrícula con celdas redondeadas y pulso en celdas de frontera."""
    ROWS, COLS, CELL, RADIUS = 14, 26, 28, 5

    def __init__(self, parent, on_press, on_move, on_release):
        w, h = self.COLS * self.CELL, self.ROWS * self.CELL
        super().__init__(parent, width=w, height=h, bg="#fbfaf6",
                         highlightthickness=0, cursor="crosshair")
        self.rects = {}
        self.on_press, self.on_move, self.on_release = on_press, on_move, on_release
        self._pulse = 0
        for r in range(self.ROWS):
            for c in range(self.COLS):
                x, y = c * self.CELL, r * self.CELL
                # CORREGIDO: ahora se pasa self.RADIUS como argumento
                self.rects[(r, c)] = self._round_rect(
                    x + 2, y + 2, x + self.CELL - 2, y + self.CELL - 2, self.RADIUS,
                    fill="#ffffff", outline="#ebe5d8")
        self.bind("<Button-1>", self.on_press)
        self.bind("<B1-Motion>", self.on_move)
        self.bind("<ButtonRelease-1>", self.on_release)
        self._animar_pulso()

    def _round_rect(self, x1, y1, x2, y2, r, **kw):
        pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
               x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
        return self.create_polygon(pts, smooth=True, **kw)

    def _animar_pulso(self):
        self._pulse = (self._pulse + 1) % 40
        self.after(90, self._animar_pulso)


class AlgoInfoPanel(tk.Frame):
    """Panel lateral con icono, título, descripción y estadísticas en vivo."""
    def __init__(self, parent):
        super().__init__(parent, bg=C_CARD, highlightbackground=C_BORDER,
                         highlightthickness=1, width=230)
        self.pack_propagate(False)
        cab = tk.Frame(self, bg=C_CARD)
        cab.pack(fill="x", padx=16, pady=(16, 0))
        self.icono = tk.Label(cab, text="🔍", font=(FONT, 22), bg=C_CARD, fg=C_INK)
        self.icono.pack(side="left")
        self.titulo = tk.Label(cab, text="—", font=(FONT, 13, "bold"), bg=C_CARD, fg=C_INK)
        self.titulo.pack(side="left", padx=(10, 0))
        self.desc = tk.Label(self, text="", font=(FONT, 9), bg=C_CARD, fg=C_MUTED,
                             wraplength=198, justify="left", anchor="w")
        self.desc.pack(anchor="w", padx=16, pady=(8, 12))

        tk.Frame(self, bg=C_BORDER, height=1).pack(fill="x", padx=16)

        self.stats = {}
        for k in ("Exploradas", "Camino", "Estado"):
            f = tk.Frame(self, bg=C_CARD)
            f.pack(fill="x", padx=16, pady=6)
            tk.Label(f, text=k.upper(), font=(FONT, 7, "bold"), bg=C_CARD, fg=C_MUTED).pack(anchor="w")
            v = tk.Label(f, text="—", font=(FONT, 12, "bold"), bg=C_CARD, fg=C_INK, anchor="w")
            v.pack(anchor="w")
            self.stats[k] = v

    def set_info(self, icono, titulo, desc, color):
        self.icono.config(text=icono)
        self.titulo.config(text=titulo, fg=color)
        self.desc.config(text=desc)

    def set_stat(self, clave, valor, color=None):
        if clave in self.stats:
            self.stats[clave].config(text=valor, fg=color or C_INK)


# ═══════════════════════════ MÓDULO BASE ══════════════════════════════════════
class Module(tk.Frame):
    """Base de cada módulo: título, subtítulo y área con márgenes."""
    def __init__(self, parent, titulo, subtitulo):
        super().__init__(parent, bg=C_BG)
        self.pad = tk.Frame(self, bg=C_BG)
        self.pad.pack(fill="both", expand=True, padx=34, pady=26)
        tk.Label(self.pad, text=titulo, font=(FONT, 22, "bold"), bg=C_BG, fg=C_INK).pack(anchor="w")
        tk.Label(self.pad, text=subtitulo, font=(FONT, 10), bg=C_BG, fg=C_MUTED,
                 justify="left").pack(anchor="w", pady=(4, 16))

    def al_mostrar(self):
        pass


# ═══════════════════════════ MÓDULO 1 · INFORMACIÓN ═══════════════════════════
class InfoModule(Module):
    def __init__(self, parent):
        super().__init__(parent, "Tipos de algoritmos",
                         "Conoce las tres familias de búsqueda y optimización que clasifica el modelo.")
        fila = tk.Frame(self.pad, bg=C_BG)
        fila.pack(anchor="w", pady=(0, 16))
        self.chips = {}
        for clave, d in INFO.items():
            chip = Chip(fila, d["nombre"], lambda k=clave: self.render(k))
            chip.pack(side="left", padx=(0, 8))
            self.chips[clave] = chip
        self.body = tk.Frame(self.pad, bg=C_BG)
        self.body.pack(fill="both", expand=True)
        self.render("NoInformados")

    def _tarjeta(self, parent, titulo, items, color, bullets=True):
        f = card(parent)
        tk.Label(f, text=titulo.upper(), font=(FONT, 8, "bold"), bg=C_CARD, fg=color).pack(
            anchor="w", padx=16, pady=(12, 4))
        texto = "\n".join(("•  " + i) for i in items) if bullets else items
        tk.Label(f, text=texto, font=(FONT, 10), bg=C_CARD, fg=C_INK, justify="left",
                 anchor="w", wraplength=340).pack(anchor="w", padx=16, pady=(0, 14), fill="x")
        return f

    def render(self, clave):
        d = INFO[clave]
        color = d["color"]
        for k, chip in self.chips.items():
            chip.set_active(k == clave, INFO[k]["color"])
        for w in self.body.winfo_children():
            w.destroy()

        tk.Label(self.body, text=d["lema"], font=(FONT, 13, "bold"), bg=C_BG, fg=color).pack(
            anchor="w", pady=(0, 10))

        hero = card(self.body)
        hero.pack(fill="x")
        tk.Frame(hero, bg=color, width=6).pack(side="left", fill="y")
        tk.Label(hero, text=d["definicion"], font=(FONT, 10), bg=C_CARD, fg=C_INK, justify="left",
                 wraplength=720, anchor="w").pack(side="left", padx=18, pady=16)

        grid = tk.Frame(self.body, bg=C_BG)
        grid.pack(fill="x", pady=12)
        grid.columnconfigure(0, weight=1, uniform="g")
        grid.columnconfigure(1, weight=1, uniform="g")
        celdas = [("Cómo funciona", d["como"]), ("Algoritmos típicos", d["ejemplos"]),
                  ("Ventajas", d["ventajas"]), ("Desventajas", d["desventajas"])]
        for i, (t, items) in enumerate(celdas):
            c = self._tarjeta(grid, t, items, color)
            c.grid(row=i // 2, column=i % 2, sticky="nsew",
                   padx=(0, 6) if i % 2 == 0 else (6, 0), pady=6)

        uso = card(self.body, bg="#fbf7ee")
        uso.pack(fill="x")
        tk.Label(uso, text="ÚSALO CUANDO", font=(FONT, 8, "bold"), bg="#fbf7ee", fg=color).pack(
            anchor="w", padx=16, pady=(10, 2))
        tk.Label(uso, text=d["usalo"], font=(FONT, 10), bg="#fbf7ee", fg=C_INK, justify="left",
                 wraplength=720, anchor="w").pack(anchor="w", padx=16, pady=(0, 12))


# ══════════════════════════ MÓDULO 2 · CLASIFICADOR ═══════════════════════════
def clasificar_texto_api(texto):
    url = f"https://machinelearningforkids.co.uk/api/scratch/{KEY}/classify"
    try:
        r = requests.get(url, params={"data": texto}, timeout=10)
        if r.ok:
            datos = r.json()
            res = sorted(((d["class_name"], float(d["confidence"])) for d in datos),
                         key=lambda x: -x[1])
            return res, None
        return None, f"Error {r.status_code}"
    except Exception as e:
        return None, str(e)


class ClasificadorModule(Module):
    def __init__(self, parent):
        super().__init__(parent, "Clasificador",
                         "Describe un algoritmo con tus palabras y el modelo te dirá a qué familia pertenece.")
        cuerpo = tk.Frame(self.pad, bg=C_BG)
        cuerpo.pack(fill="both", expand=True)
        cuerpo.columnconfigure(0, weight=4, uniform="c")
        cuerpo.columnconfigure(1, weight=6, uniform="c")
        cuerpo.rowconfigure(0, weight=1)

        izq = tk.Frame(cuerpo, bg=C_BG)
        izq.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        section_label(izq, "TU FRASE")
        self.caja = tk.Frame(izq, bg=C_BORDER, padx=1, pady=1)
        self.caja.pack(fill="x")
        self.txt = tk.Text(self.caja, height=5, font=(FONT, 12), bg=C_CARD, fg=C_INK,
                           insertbackground=C_INK, relief="flat", bd=0, wrap="word", padx=12, pady=10)
        self.txt.pack(fill="x")
        self.txt.bind("<Return>", self._enter)
        self.txt.bind("<FocusIn>", lambda e: self.caja.config(bg=C_INK))
        self.txt.bind("<FocusOut>", lambda e: self.caja.config(bg=C_BORDER))
        tk.Frame(izq, bg=C_BG, height=14).pack()
        self.btn = PillButton(izq, "Analizar frase", self.procesar)
        self.btn.pack(fill="x")
        self.lbl_estado = tk.Label(izq, text="Enter para analizar · Shift+Enter para salto de línea",
                                   font=(FONT, 8), bg=C_BG, fg=C_MUTED, wraplength=300, justify="left")
        self.lbl_estado.pack(pady=(8, 0), anchor="w")

        der = tk.Frame(cuerpo, bg=C_BG)
        der.grid(row=0, column=1, sticky="nsew", padx=(14, 0))
        hero = card(der)
        hero.pack(fill="x")
        self.franja = tk.Frame(hero, bg=C_BORDER, width=8)
        self.franja.pack(side="left", fill="y")
        hi = tk.Frame(hero, bg=C_CARD)
        hi.pack(side="left", fill="both", expand=True, padx=22, pady=18)
        tk.Label(hi, text="RESULTADO", font=(FONT, 8, "bold"), bg=C_CARD, fg=C_MUTED).pack(anchor="w")
        self.lbl_hero_texto = tk.Label(hi, text="“Aún no has analizado nada”", font=(FONT, 10, "italic"),
                                       bg=C_CARD, fg=C_MUTED, wraplength=400, justify="left")
        self.lbl_hero_texto.pack(anchor="w", pady=(6, 10))
        fh = tk.Frame(hi, bg=C_CARD)
        fh.pack(fill="x")
        self.lbl_hero_cat = tk.Label(fh, text="———", font=(FONT, 22, "bold"), bg=C_CARD, fg=C_INK)
        self.lbl_hero_cat.pack(side="left")
        self.lbl_hero_pct = tk.Label(fh, text="", font=(FONT, 26, "bold"), bg=C_CARD, fg=C_INK)
        self.lbl_hero_pct.pack(side="right")
        self.lbl_hero_desc = tk.Label(hi, text="Escribe una frase y pulsa «Analizar frase».",
                                      font=(FONT, 9), bg=C_CARD, fg=C_MUTED, wraplength=400, justify="left")
        self.lbl_hero_desc.pack(anchor="w", pady=(2, 0))

        section_label(der, "PROBABILIDAD POR CATEGORÍA", pady=(18, 6))
        prob = card(der)
        prob.pack(fill="x")
        pi = tk.Frame(prob, bg=C_CARD)
        pi.pack(fill="x", padx=22, pady=10)
        self.filas = {}
        for clave, (color, titulo, _) in CATEGORIAS.items():
            f = tk.Frame(pi, bg=C_CARD)
            f.pack(fill="x", pady=5)
            top = tk.Frame(f, bg=C_CARD)
            top.pack(fill="x")
            tk.Label(top, text="●", fg=color, bg=C_CARD, font=(FONT, 9)).pack(side="left")
            ln = tk.Label(top, text=titulo, font=(FONT, 10), bg=C_CARD, fg=C_MUTED)
            ln.pack(side="left", padx=6)
            lp = tk.Label(top, text="0%", font=(FONT, 10), bg=C_CARD, fg=C_MUTED)
            lp.pack(side="right")
            b = Bar(f)
            b.pack(fill="x", pady=(4, 0))
            self.filas[clave] = (ln, lp, b)

        section_label(der, "HISTORIAL", pady=(18, 6))
        hist = card(der)
        hist.pack(fill="x")
        self.frame_hist = tk.Frame(hist, bg=C_CARD)
        self.frame_hist.pack(fill="x", padx=18, pady=10)
        self.lbl_hist_vacio = tk.Label(self.frame_hist, text="Aún no hay análisis.",
                                       font=(FONT, 9, "italic"), bg=C_CARD, fg=C_MUTED)
        self.lbl_hist_vacio.pack(anchor="w")

    def al_mostrar(self):
        self.txt.focus_set()

    def _enter(self, event):
        if event.state & 0x0001:
            return None
        self.procesar()
        return "break"

    def procesar(self):
        texto = self.txt.get("1.0", "end").strip()
        if not texto:
            messagebox.showwarning("Campo vacío", "Por favor ingresa una descripción para analizar.")
            return
        self.btn.set_state(False, "Analizando…")
        self.lbl_estado.config(text="Consultando el modelo de IA…", fg=C_MUTED)

        def tarea():
            res, err = clasificar_texto_api(texto)
            try:
                self.after(0, self.actualizar, texto, res, err)
            except Exception:
                pass

        threading.Thread(target=tarea, daemon=True).start()

    def actualizar(self, texto, res, err):
        self.btn.set_state(True, "Analizar frase")
        if not res:
            self.lbl_estado.config(text=f"Error al clasificar: {err or 'sin respuesta'}", fg=C_ERR)
            return
        self.lbl_estado.config(text="✓ Análisis completado", fg=C_OK)
        probs = dict(res)
        clase, pct = res[0]
        color, titulo, desc = CATEGORIAS.get(clase, (C_INK, clase, ""))
        self.franja.config(bg=color)
        self.lbl_hero_texto.config(text=f"“{texto}”", fg=C_MUTED)
        self.lbl_hero_cat.config(text=titulo, fg=color)
        self.lbl_hero_desc.config(text=desc)
        self.lbl_hero_pct.config(text=f"{pct:.0f}%", fg=color)
        for clave, (ln, lp, barra) in self.filas.items():
            c = CATEGORIAS[clave][0]
            v = probs.get(clave, 0.0)
            gan = clave == clase
            ln.config(fg=C_INK if gan else C_MUTED, font=(FONT, 10, "bold" if gan else "normal"))
            lp.config(text=f"{v:.0f}%", fg=C_INK if gan else C_MUTED)
            barra.set(v, c if gan else "#cfc7b6")
        self._historial(texto, titulo, pct, color)

    def _historial(self, texto, titulo, pct, color):
        previos = [w for w in self.frame_hist.winfo_children() if w is not self.lbl_hist_vacio]
        self.lbl_hist_vacio.pack_forget()
        fila = tk.Frame(self.frame_hist, bg=C_CARD)
        if previos:
            fila.pack(fill="x", pady=3, before=previos[0])
        else:
            fila.pack(fill="x", pady=3)
        tk.Label(fila, text="●", fg=color, bg=C_CARD, font=(FONT, 8)).pack(side="left")
        corto = texto if len(texto) <= 34 else texto[:33] + "…"
        tk.Label(fila, text=corto, fg=C_INK, bg=C_CARD, font=(FONT, 9), anchor="w").pack(side="left", padx=8)
        tk.Label(fila, text=f"{titulo} · {pct:.0f}%", fg=C_MUTED, bg=C_CARD, font=(FONT, 9)).pack(side="right")
        for w in previos[2:]:
            w.destroy()


# ═══════════════════════════ MÓDULO 3 · EVALUACIÓN ════════════════════════════
class EvaluacionModule(Module):
    def __init__(self, parent, ir_a):
        super().__init__(parent, "Evaluación",
                         "Pon a prueba lo que aprendiste. Elige una respuesta por pregunta.")
        self.ir_a = ir_a
        self.area = tk.Frame(self.pad, bg=C_BG)
        self.area.pack(fill="both", expand=True)
        self.nueva()

    def nueva(self):
        self.preguntas = random.sample(QUIZ, len(QUIZ))
        self.i, self.puntos = 0, 0
        self.mostrar()

    def _limpiar(self):
        for w in self.area.winfo_children():
            w.destroy()

    def mostrar(self):
        self._limpiar()
        total = len(self.preguntas)
        if self.i >= total:
            self.resultado()
            return
        q = self.preguntas[self.i]
        self.respondida = False

        top = tk.Frame(self.area, bg=C_BG)
        top.pack(fill="x")
        tk.Label(top, text=f"PREGUNTA {self.i + 1} DE {total}", font=(FONT, 8, "bold"),
                 bg=C_BG, fg=C_MUTED).pack(side="left")
        tk.Label(top, text=f"Aciertos: {self.puntos}", font=(FONT, 9, "bold"),
                 bg=C_BG, fg=C_INK).pack(side="right")
        prog = Bar(self.area, bg=C_BG, height=8)
        prog.pack(fill="x", pady=(6, 16))
        prog.set(self.i / total * 100, C_INK, animate=False)

        tk.Label(self.area, text=q["p"], font=(FONT, 16, "bold"), bg=C_BG, fg=C_INK,
                 wraplength=760, justify="left", anchor="w").pack(anchor="w", pady=(0, 16))

        self.opciones = {}
        orden = list(enumerate(q["op"]))
        random.shuffle(orden)
        letras = "ABCD"
        for pos, (idx, texto) in enumerate(orden):
            lbl = tk.Label(self.area, text=f"{letras[pos]}   {texto}", font=(FONT, 11), bg=C_CARD,
                           fg=C_INK, anchor="w", justify="left", wraplength=740, padx=16, pady=12,
                           cursor="hand2", highlightbackground=C_BORDER, highlightthickness=1)
            lbl.pack(fill="x", pady=4)
            lbl.bind("<Button-1>", lambda e, i=idx: self.responder(i))
            lbl.bind("<Enter>", lambda e, w=lbl: (not self.respondida) and w.config(bg="#faf8f3"))
            lbl.bind("<Leave>", lambda e, w=lbl: (not self.respondida) and w.config(bg=C_CARD))
            self.opciones[idx] = lbl

        self.fb = tk.Label(self.area, text="", font=(FONT, 10), bg=C_BG, fg=C_INK,
                           wraplength=760, justify="left", anchor="w")
        self.fb.pack(anchor="w", pady=(14, 8))
        self.btn_sig = PillButton(self.area, "Siguiente" if self.i < total - 1 else "Ver resultado",
                                  self.siguiente, width=200)

    def responder(self, idx):
        if self.respondida:
            return
        self.respondida = True
        q = self.preguntas[self.i]
        ok = idx == q["ok"]
        if ok:
            self.puntos += 1
        self.opciones[q["ok"]].config(bg=C_OK_BG, highlightbackground=C_OK, cursor="arrow")
        if not ok:
            self.opciones[idx].config(bg=C_ERR_BG, highlightbackground=C_ERR)
        for w in self.opciones.values():
            w.config(cursor="arrow")
        self.fb.config(text=("✓ ¡Correcto! " if ok else "✗ Incorrecto. ") + q["e"],
                       fg=C_OK if ok else C_ERR)
        self.btn_sig.pack(anchor="w")

    def siguiente(self):
        self.i += 1
        self.mostrar()

    def resultado(self):
        total = len(self.preguntas)
        pct = self.puntos / total * 100
        if pct >= 90:
            msg, color = "¡Excelente! Dominas los tres tipos de algoritmos.", C_OK
        elif pct >= 60:
            msg, color = "¡Buen trabajo! Un repaso más y lo tendrás perfecto.", "#c98a0f"
        else:
            msg, color = "Repasa el módulo de Información e inténtalo de nuevo.", C_ERR
        c = card(self.area)
        c.pack(fill="x", pady=10)
        tk.Frame(c, bg=color, height=6).pack(fill="x")
        tk.Label(c, text="TU RESULTADO", font=(FONT, 8, "bold"), bg=C_CARD, fg=C_MUTED).pack(pady=(24, 0))
        tk.Label(c, text=f"{self.puntos} / {total}", font=(FONT, 48, "bold"), bg=C_CARD, fg=color).pack()
        tk.Label(c, text=f"{pct:.0f}% de aciertos", font=(FONT, 11), bg=C_CARD, fg=C_MUTED).pack()
        tk.Label(c, text=msg, font=(FONT, 12), bg=C_CARD, fg=C_INK).pack(pady=(14, 26))
        fila = tk.Frame(self.area, bg=C_BG)
        fila.pack(pady=14)
        PillButton(fila, "Intentar de nuevo", self.nueva, width=200).pack(side="left", padx=6)
        GhostButton(fila, "Repasar información", lambda: self.ir_a("info")).pack(side="left", padx=6)


# ═══════════════════════════ MÓDULO 4 · SIMULADOR ═════════════════════════════
SIM_FAMILIAS = {
    "NoInformados": {
        "icono": "🔍",
        "color": "#7c5cd6",
        "nombre": "No informada",
        "subtitulo": "Explora sin pistas",
        "algoritmos": {
            "BFS": ("Explora nivel por nivel con una cola. Garantiza el camino más corto, "
                    "pero visita muchísimas celdas."),
            "DFS": ("Se adentra lo más posible con una pila. Rápido de programar, "
                    "pero el camino suele ser largo."),
            "CostoUniforme": ("Dijkstra: expande siempre el nodo de menor costo acumulado g(n). "
                              "Óptimo cuando los costos importan."),
        },
    },
    "Informados": {
        "icono": "🧭",
        "color": "#2e9d6b",
        "nombre": "Informada",
        "subtitulo": "Se guía por heurística",
        "algoritmos": {
            "Voraz": ("Elige la celda que parece más cerca de la meta (solo h). "
                      "Veloz, pero no garantiza el mejor camino."),
            "A*": ("Combina lo recorrido y lo que falta: f = g + h. Con una heurística "
                   "admisible encuentra el camino óptimo."),
        },
    },
    "Evolutivo": {
        "icono": "🧬",
        "color": "#c98a0f",
        "nombre": "Evolutiva",
        "subtitulo": "Población que evoluciona",
        "algoritmos": {
            "Genetico": ("Mantiene una población de rutas y las mejora con selección, "
                         "cruce y mutación generación tras generación."),
        },
    },
}

SIM_COLORES = {
    "empty": "#ffffff", "wall": "#1f2430", "start": "#2e9d6b", "goal": "#d9534f",
    "front": "#f6d98a", "visit": "#cfe0f7", "path": "#7c5cd6",
}


class SimuladorModule(Module):
    def __init__(self, parent):
        super().__init__(parent, "Simulador de búsqueda",
                         "Compara las tres familias: no informada, informada y evolutiva.")

        self.walls = set()
        self.start, self.goal = (7, 3), (7, 22)
        self.estado = {}
        self.familia = "Informados"
        self.alg = "A*"
        self.gen = None
        self.running = False
        self.job = None
        self.drag = None
        self.visitadas = 0
        self.generacion = 0

        # ── Fila de FamilyChips ──
        fila_fam = tk.Frame(self.pad, bg=C_BG)
        fila_fam.pack(fill="x", pady=(0, 10))
        self.fam_chips = {}
        for clave, d in SIM_FAMILIAS.items():
            chip = FamilyChip(fila_fam, d["icono"], d["nombre"], d["subtitulo"],
                              d["color"], lambda k=clave: self.elegir_familia(k))
            chip.pack(side="left", padx=(0, 10))
            self.fam_chips[clave] = chip

        # ── Pestañas de algoritmos de la familia activa ──
        self.tabs_frame = tk.Frame(self.pad, bg=C_BG)
        self.tabs_frame.pack(fill="x", pady=(0, 8))

        # ── Cuerpo: grid + panel ──
        cuerpo = tk.Frame(self.pad, bg=C_BG)
        cuerpo.pack(fill="both", expand=True)

        marco = tk.Frame(cuerpo, bg=C_BORDER, padx=1, pady=1)
        marco.pack(side="left")
        self.grid_cv = GridCanvas(marco, self._press, self._move, self._release)
        self.grid_cv.pack()

        self.panel = AlgoInfoPanel(cuerpo)
        self.panel.pack(side="left", fill="y", padx=(14, 0))

        # ── Leyenda ──
        leyenda = tk.Frame(self.pad, bg=C_BG)
        leyenda.pack(anchor="w", pady=(10, 0))
        for k, t in (("start", "Inicio"), ("goal", "Meta"), ("wall", "Muro"),
                     ("front", "Frontera"), ("visit", "Explorada"), ("path", "Camino")):
            tk.Label(leyenda, text="■", fg=SIM_COLORES[k], bg=C_BG, font=(FONT, 11)).pack(side="left")
            tk.Label(leyenda, text=t, fg=C_MUTED, bg=C_BG, font=(FONT, 8)).pack(side="left", padx=(1, 12))

        # ── Controles ──
        ctl = tk.Frame(self.pad, bg=C_BG)
        ctl.pack(fill="x", pady=(10, 8))
        self.btn = PillButton(ctl, "Ejecutar", self.alternar, height=40, width=130)
        self.btn.pack(side="left")
        GhostButton(ctl, "Limpiar ruta", self.limpiar_ruta).pack(side="left", padx=(10, 0))
        GhostButton(ctl, "Laberinto", self.aleatorio).pack(side="left", padx=(8, 0))
        GhostButton(ctl, "Borrar muros", self.borrar_muros).pack(side="left", padx=(8, 0))
        tk.Label(ctl, text="Velocidad", font=(FONT, 9), bg=C_BG, fg=C_MUTED).pack(side="left", padx=(18, 6))
        self.vel = tk.Scale(ctl, from_=1, to=10, orient="horizontal", length=120, showvalue=0,
                            bg=C_BG, troughcolor=C_TRACK, highlightthickness=0, bd=0, sliderrelief="flat")
        self.vel.set(6)
        self.vel.pack(side="left")

        self.elegir_familia("Informados")
        self._pintar_todo()

    # ── pintado ──
    def _color(self, n):
        if n == self.start:
            return SIM_COLORES["start"]
        if n == self.goal:
            return SIM_COLORES["goal"]
        if n in self.walls:
            return SIM_COLORES["wall"]
        return SIM_COLORES[self.estado.get(n, "empty")]

    def _pintar(self, n):
        self.grid_cv.itemconfig(self.grid_cv.rects[n], fill=self._color(n))

    def _pintar_todo(self):
        for n in self.grid_cv.rects:
            self._pintar(n)

    # ── selección de familia / algoritmo ──
    def elegir_familia(self, familia):
        self.familia = familia
        for k, chip in self.fam_chips.items():
            chip.set_active(k == familia)
        # Reconstruir pestañas
        for w in self.tabs_frame.winfo_children():
            w.destroy()
        self.tabs = {}
        d = SIM_FAMILIAS[familia]
        for alg in d["algoritmos"]:
            tab = AlgoTab(self.tabs_frame, alg, lambda a=alg: self.elegir_algoritmo(a))
            tab.pack(side="left", padx=(0, 4))
            tab.configure(width=max(80, len(alg) * 9 + 24))
            self.tabs[alg] = tab
        # Elegir el primero por defecto
        primero = next(iter(d["algoritmos"]))
        self.elegir_algoritmo(primero)

    def elegir_algoritmo(self, alg):
        self.alg = alg
        d = SIM_FAMILIAS[self.familia]
        for a, tab in self.tabs.items():
            tab.set_active(a == alg, d["color"])
        desc = d["algoritmos"][alg]
        self.panel.set_info(d["icono"], alg, desc, d["color"])
        self.limpiar_ruta()

    # ── interacción con la cuadrícula ──
    def _celda(self, ev):
        c, r = ev.x // self.grid_cv.CELL, ev.y // self.grid_cv.CELL
        if 0 <= r < self.grid_cv.ROWS and 0 <= c < self.grid_cv.COLS:
            return (r, c)
        return None

    def _press(self, ev):
        if self.running:
            return
        n = self._celda(ev)
        if not n:
            return
        if self.estado:
            self.limpiar_ruta()
        if n == self.start:
            self.drag = "start"
        elif n == self.goal:
            self.drag = "goal"
        else:
            self.drag = "del" if n in self.walls else "add"
            self._aplicar(n)

    def _move(self, ev):
        if self.running or not self.drag:
            return
        n = self._celda(ev)
        if n:
            self._aplicar(n)

    def _release(self, ev):
        self.drag = None

    def _aplicar(self, n):
        if self.drag in ("add", "del"):
            if n in (self.start, self.goal):
                return
            (self.walls.add if self.drag == "add" else self.walls.discard)(n)
            self._pintar(n)
        elif n not in self.walls and n not in (self.start, self.goal):
            viejo = self.start if self.drag == "start" else self.goal
            if self.drag == "start":
                self.start = n
            else:
                self.goal = n
            self._pintar(viejo)
            self._pintar(n)

    def aleatorio(self):
        self.detener()
        self.limpiar_ruta()
        self.walls = {(r, c) for r in range(self.grid_cv.ROWS) for c in range(self.grid_cv.COLS)
                      if random.random() < 0.28 and (r, c) not in (self.start, self.goal)}
        self._pintar_todo()

    def borrar_muros(self):
        self.detener()
        self.limpiar_ruta()
        self.walls.clear()
        self._pintar_todo()

    def limpiar_ruta(self):
        self.detener()
        self.estado = {}
        self.visitadas = 0
        self.generacion = 0
        self.panel.set_stat("Exploradas", "0")
        self.panel.set_stat("Camino", "—")
        self.panel.set_stat("Estado", "Listo")
        self._pintar_todo()

    # ── ejecución ──
    def alternar(self):
        if self.running:
            self.detener()
            self.panel.set_stat("Estado", "Detenido", C_MUTED)
        else:
            self.ejecutar()

    def detener(self):
        self.running = False
        if self.job:
            try:
                self.after_cancel(self.job)
            except Exception:
                pass
            self.job = None
        self.btn.set_state(True, "Ejecutar")

    def ejecutar(self):
        self.limpiar_ruta()
        if self.alg == "Genetico":
            self.gen = genetico(self.start, self.goal, self.walls,
                                self.grid_cv.ROWS, self.grid_cv.COLS)
        else:
            self.gen = buscar(self.alg, self.start, self.goal, self.walls,
                              self.grid_cv.ROWS, self.grid_cv.COLS)
        self.running = True
        self.visitadas = 0
        self.generacion = 0
        self.btn.set_state(True, "Detener")
        self.panel.set_stat("Estado", "Explorando…", C_MUTED)
        self._tick()

    def _tick(self):
        if not self.running:
            return
        v = self.vel.get()
        pasos = 1 + (v - 1) // 3

        for _ in range(pasos):
            try:
                tipo, dato = next(self.gen)
            except StopIteration:
                self._fin(None)
                return
            if tipo == "visit":
                self.visitadas += 1
                self.estado[dato] = "visit"
                self._pintar(dato)
                self.panel.set_stat("Exploradas", str(self.visitadas))
            elif tipo == "front":
                if dato not in self.estado and dato not in self.walls \
                        and dato not in (self.start, self.goal):
                    self.estado[dato] = "front"
                    self._pintar(dato)
            elif tipo == "gen":
                # La generación evolutiva avanza: limpiamos la "frontera" anterior
                self.generacion = dato + 1
                for k in list(self.estado.keys()):
                    if self.estado[k] == "front":
                        del self.estado[k]
                        self._pintar(k)
                self.panel.set_stat("Exploradas", f"Gen {self.generacion}")
            else:  # done
                self._fin(dato)
                return
        self.job = self.after(int(260 / (v ** 1.2)) + 4, self._tick)

    def _fin(self, camino):
        self.running = False
        self.job = None
        self.btn.set_state(True, "Ejecutar")
        if camino:
            for n in camino:
                self.estado[n] = "path"
                self._pintar(n)
            self.panel.set_stat("Camino", f"{len(camino) - 1} pasos")
            self.panel.set_stat("Estado", "¡Meta encontrada!", C_OK)
        else:
            self.panel.set_stat("Estado", "Sin solución", C_ERR)


# ═══════════════════════════════════ APP ══════════════════════════════════════
class NavItem(tk.Frame):
    def __init__(self, parent, num, texto, comando):
        super().__init__(parent, bg=C_SIDE, cursor="hand2")
        self.barra = tk.Frame(self, bg=C_SIDE, width=4)
        self.barra.pack(side="left", fill="y")
        self.n = tk.Label(self, text=num, font=(FONT, 9, "bold"), bg=C_SIDE, fg=C_SIDE_MUTED, width=3)
        self.n.pack(side="left", pady=14, padx=(10, 0))
        self.t = tk.Label(self, text=texto, font=(FONT, 11), bg=C_SIDE, fg="#e9e4d8", anchor="w")
        self.t.pack(side="left", fill="x", expand=True)
        self.activo = False
        for w in (self, self.n, self.t, self.barra):
            w.bind("<Button-1>", lambda e: comando())
            w.bind("<Enter>", lambda e: self._bg(C_SIDE_HOVER))
            w.bind("<Leave>", lambda e: self._bg(C_SIDE_ACTIVE if self.activo else C_SIDE))

    def _bg(self, color):
        for w in (self, self.n, self.t):
            w.config(bg=color)

    def set_active(self, on):
        self.activo = on
        self._bg(C_SIDE_ACTIVE if on else C_SIDE)
        self.barra.config(bg="#f4f0e8" if on else C_SIDE)
        self.t.config(font=(FONT, 11, "bold" if on else "normal"))


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Algoritmos de IA · Aprende, clasifica y practica")
        self.geometry("1120x760")
        self.minsize(1120, 760)
        self.configure(bg=C_BG)

        side = tk.Frame(self, bg=C_SIDE, width=230)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)
        tk.Label(side, text="Algoritmos\nde IA", font=(FONT, 20, "bold"), bg=C_SIDE, fg="#f4f0e8",
                 justify="left").pack(anchor="w", padx=24, pady=(30, 4))
        tk.Label(side, text="Búsqueda y optimización", font=(FONT, 9), bg=C_SIDE,
                 fg=C_SIDE_MUTED).pack(anchor="w", padx=24, pady=(0, 30))

        self.cont = tk.Frame(self, bg=C_BG)
        self.cont.pack(side="left", fill="both", expand=True)

        self.modulos = {
            "info": InfoModule(self.cont),
            "clasif": ClasificadorModule(self.cont),
            "eval": EvaluacionModule(self.cont, self.mostrar),
            "sim": SimuladorModule(self.cont),
        }
        self.navs = {}
        for k, num, texto in (("info", "01", "Información"), ("clasif", "02", "Clasificador"),
                              ("eval", "03", "Evaluación"), ("sim", "04", "Simulador")):
            item = NavItem(side, num, texto, lambda x=k: self.mostrar(x))
            item.pack(fill="x")
            self.navs[k] = item
        tk.Label(side, text="Proyecto de IA", font=(FONT, 8), bg=C_SIDE,
                 fg=C_SIDE_MUTED).pack(side="bottom", pady=18)
        self.mostrar("info")

    def mostrar(self, clave):
        for k, m in self.modulos.items():
            m.pack_forget()
            self.navs[k].set_active(k == clave)
        self.modulos[clave].pack(fill="both", expand=True)
        self.modulos[clave].al_mostrar()


if __name__ == "__main__":
    App().mainloop()