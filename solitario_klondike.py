# =============================================================================
#  SOLITARIO KLONDIKE CLÁSICO  🃏
#  Desarrollado con Python + Pygame
# =============================================================================
#
#  ¿QUÉ ES ESTE ARCHIVO?
#  ----------------------
#  Este es el código fuente completo del juego de Solitario (también llamado
#  Klondike), escrito en Python usando la librería Pygame para gráficos.
#
#  PARA EJECUTARLO NECESITAS:
#  --------------------------
#  1. Tener Python instalado (versión 3.7 o superior)
#  2. Instalar Pygame con este comando en tu terminal:
#       pip install pygame
#  3. Ejecutar este archivo:
#       python solitario_klondike.py
#
#  ESTRUCTURA DEL CÓDIGO:
#  ----------------------
#  El código está organizado en secciones claramente marcadas:
#    [1] Importaciones y constantes
#    [2] Clase Carta     → representa cada carta individual
#    [3] Clase Mazo      → maneja la baraja completa
#    [4] Clase Juego     → contiene toda la lógica del juego
#    [5] Función main    → punto de entrada del programa
#
# =============================================================================


# =============================================================================
# [1] IMPORTACIONES Y CONSTANTES
# =============================================================================

# 'pygame' es la librería que nos permite crear ventanas, dibujar y capturar
# eventos del mouse/teclado.
import pygame

# 'random' nos permite mezclar las cartas aleatoriamente.
import random

# 'sys' nos permite salir del programa limpiamente.
import sys


# --- COLORES (en formato RGB: Red, Green, Blue, cada uno de 0 a 255) ---
# Definir colores como constantes hace el código más legible.
# En lugar de escribir (0, 128, 0) podemos escribir VERDE.

VERDE_MESA    = (0, 100, 50)      # Color del tapete de la mesa
BLANCO        = (255, 255, 255)   # Fondo de las cartas
NEGRO         = (0, 0, 0)         # Bordes y texto negro
ROJO          = (200, 0, 0)       # Corazones y Diamantes
GRIS_CLARO    = (200, 200, 200)   # Borde de cartas y zonas vacías
GRIS_OSCURO   = (100, 100, 100)   # Sombreado
AMARILLO      = (255, 215, 0)     # Destacar carta seleccionada
AZUL_DORSO    = (30, 60, 150)     # Color del dorso de la carta
AZUL_OSCURO   = (20, 40, 100)     # Patrón del dorso


# --- DIMENSIONES DE LA VENTANA ---
ANCHO_VENTANA = 900               # Ancho en píxeles
ALTO_VENTANA  = 700               # Alto en píxeles


# --- DIMENSIONES DE LAS CARTAS ---
ANCHO_CARTA = 80                  # Ancho de cada carta en píxeles
ALTO_CARTA  = 110                 # Alto de cada carta en píxeles
RADIO_BORDE = 8                   # Redondeo de las esquinas


# --- ESPACIADO Y POSICIONES ---
MARGEN_X       = 20               # Margen izquierdo
MARGEN_Y       = 20               # Margen superior
ESPACIO_COLS   = 20               # Espacio entre columnas del tablero
DESFASE_CARTA  = 25               # Cuántos píxeles se desplaza cada carta hacia abajo


# --- PALOS Y VALORES DE LAS CARTAS ---
# Usamos símbolos Unicode para los palos de las cartas.
# ♠ = espadas, ♥ = corazones, ♦ = diamantes, ♣ = tréboles
PALOS  = ['♠', '♥', '♦', '♣']
VALORES = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']

# Diccionario que mapea cada valor a su número para comparaciones
# Ejemplo: 'A' vale 1, 'K' vale 13
VALOR_NUMERICO = {v: i+1 for i, v in enumerate(VALORES)}

# Palos rojos (usados para verificar colores alternados al mover cartas)
PALOS_ROJOS = {'♥', '♦'}


# =============================================================================
# [2] CLASE CARTA
# =============================================================================
# Una CLASE es como un molde o plantilla para crear objetos.
# La clase Carta describe cómo es y qué puede hacer una carta de naipes.

class Carta:
    """
    Representa una carta individual del mazo.

    Atributos:
        palo  (str) : El palo de la carta (♠, ♥, ♦, ♣)
        valor (str) : El valor de la carta (A, 2, 3, ..., K)
        boca_arriba (bool): True si la carta está visible, False si está boca abajo
    """

    def __init__(self, palo, valor):
        """
        Constructor: se llama cuando creamos una nueva Carta.
        Ejemplo: carta = Carta('♥', 'A') crea el As de Corazones.
        """
        self.palo        = palo
        self.valor       = valor
        self.boca_arriba = False   # Por defecto, la carta nace boca abajo

    def voltear(self):
        """Voltea la carta: si está boca abajo la pone boca arriba y viceversa."""
        self.boca_arriba = not self.boca_arriba

    def es_roja(self):
        """Retorna True si la carta es de palo rojo (corazones o diamantes)."""
        return self.palo in PALOS_ROJOS

    def valor_numerico(self):
        """Retorna el valor numérico de la carta (As=1, 2=2, ..., Rey=13)."""
        return VALOR_NUMERICO[self.valor]

    def dibujar(self, surface, x, y, seleccionada=False):
        """
        Dibuja la carta en la pantalla en la posición (x, y).

        Parámetros:
            surface     : La ventana de Pygame donde dibujar
            x, y        : Coordenadas de la esquina superior izquierda
            seleccionada: Si True, dibuja un borde amarillo (carta elegida)
        """
        # Creamos un rectángulo para la carta
        rect = pygame.Rect(x, y, ANCHO_CARTA, ALTO_CARTA)

        if self.boca_arriba:
            # === CARA VISIBLE ===

            # 1) Fondo blanco con bordes redondeados
            pygame.draw.rect(surface, BLANCO, rect, border_radius=RADIO_BORDE)

            # 2) Borde: amarillo si está seleccionada, gris claro si no
            color_borde = AMARILLO if seleccionada else GRIS_CLARO
            pygame.draw.rect(surface, color_borde, rect, width=2, border_radius=RADIO_BORDE)

            # 3) Elegimos el color del texto según el palo
            color_texto = ROJO if self.es_roja() else NEGRO

            # 4) Creamos la fuente para escribir en la carta
            FUENTE_UNICODE = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
            fuente = pygame.font.Font(FUENTE_UNICODE, 18)

            # 5) Escribimos el valor en la esquina superior izquierda
            texto_val = fuente.render(self.valor, True, color_texto)
            surface.blit(texto_val, (x + 5, y + 5))

            # 6) Escribimos el palo debajo del valor
            texto_palo = fuente.render(self.palo, True, color_texto)
            surface.blit(texto_palo, (x + 5, y + 18))

            # 7) Símbolo grande del palo en el centro de la carta
            fuente_grande = pygame.font.Font(FUENTE_UNICODE, 42)
            simbolo = fuente_grande.render(self.palo, True, color_texto)
            # Centramos el símbolo en la carta
            sx = x + (ANCHO_CARTA - simbolo.get_width()) // 2
            sy = y + (ALTO_CARTA  - simbolo.get_height()) // 2
            surface.blit(simbolo, (sx, sy))

            # 8) Valor en la esquina inferior derecha (invertido visualmente)
            texto_val2 = fuente.render(self.valor, True, color_texto)
            surface.blit(texto_val2, (x + ANCHO_CARTA - texto_val2.get_width() - 5,
                                       y + ALTO_CARTA  - texto_val2.get_height() - 5))

        else:
            # === DORSO (carta boca abajo) ===

            # 1) Fondo azul oscuro
            pygame.draw.rect(surface, AZUL_DORSO, rect, border_radius=RADIO_BORDE)

            # 2) Patrón de rombos para decorar el dorso
            for fila in range(3, ALTO_CARTA - 3, 12):
                for col in range(3, ANCHO_CARTA - 3, 12):
                    punto = (x + col, y + fila)
                    pygame.draw.circle(surface, AZUL_OSCURO, punto, 3)

            # 3) Borde gris claro
            pygame.draw.rect(surface, GRIS_CLARO, rect, width=2, border_radius=RADIO_BORDE)

    def __repr__(self):
        """
        Representación en texto de la carta (útil para depuración).
        Ejemplo: print(carta) mostrará "A♥"
        """
        return f"{self.valor}{self.palo}"


# =============================================================================
# [3] CLASE MAZO
# =============================================================================

class Mazo:
    """
    Representa el mazo completo de 52 cartas.
    Se encarga de crear, mezclar y repartir las cartas.
    """

    def __init__(self):
        """
        Crea un mazo estándar de 52 cartas (4 palos × 13 valores)
        y lo mezcla aleatoriamente.
        """
        # Usamos comprensión de listas: creamos una Carta por cada combinación
        # de palo y valor. Esto genera exactamente 4 × 13 = 52 cartas.
        self.cartas = [Carta(palo, valor)
                       for palo in PALOS
                       for valor in VALORES]

        # Mezclamos el mazo aleatoriamente
        random.shuffle(self.cartas)

    def sacar_carta(self):
        """
        Saca y retorna la última carta del mazo (como si la tomáramos de arriba).
        Si el mazo está vacío, retorna None.
        """
        if self.cartas:
            return self.cartas.pop()   # pop() elimina y retorna el último elemento
        return None

    def __len__(self):
        """Permite usar len(mazo) para saber cuántas cartas quedan."""
        return len(self.cartas)


# =============================================================================
# [4] CLASE JUEGO
# =============================================================================

class Juego:
    """
    Clase principal que maneja toda la lógica y visualización del Solitario.

    ESTRUCTURA DEL TABLERO:
    -----------------------
    El Solitario Klondike tiene estas zonas:

    [STOCK] [WASTE]    [F1] [F2] [F3] [F4]
      ↓        ↓        ↓    ↓    ↓    ↓
    Mazo   Descarte  Fundaciones (objetivo: A→K por palo)

    [COL1] [COL2] [COL3] [COL4] [COL5] [COL6] [COL7]
      ↓      ↓      ↓      ↓      ↓      ↓      ↓
    7 columnas del tableau (donde se juega principalmente)
    """

    def __init__(self):
        """Inicializa Pygame, crea la ventana y comienza una nueva partida."""

        # --- Inicialización de Pygame ---
        pygame.init()
        # Inicializamos específicamente el módulo de fuentes
        pygame.font.init()

        # Creamos la ventana del juego
        self.ventana = pygame.display.set_mode((ANCHO_VENTANA, ALTO_VENTANA))
        pygame.display.set_caption("🃏 Solitario Klondike Clásico")

        # Reloj para controlar los FPS (fotogramas por segundo)
        self.reloj = pygame.time.Clock()

        # --- Variables de estado del juego ---
        self.carta_seleccionada  = None   # Carta actualmente seleccionada por el jugador
        self.origen_seleccion    = None   # De dónde viene la carta seleccionada
        self.indice_seleccion    = None   # Índice dentro de la pila de origen

        # Iniciamos la partida
        self.nueva_partida()

    def nueva_partida(self):
        """
        Configura el tablero para una nueva partida.

        Esta función:
        1. Crea y mezcla un nuevo mazo
        2. Reparte las cartas en las 7 columnas del tableau
        3. Inicializa el stock, waste y fundaciones vacías
        """

        # Creamos un mazo fresco y mezclado
        mazo = Mazo()

        # --- TABLEAU: Las 7 columnas del juego ---
        # En Klondike, la columna N tiene N cartas, con la última boca arriba.
        # Columna 1: 1 carta. Columna 2: 2 cartas. ... Columna 7: 7 cartas.
        self.tableau = []
        for i in range(7):
            columna = []
            for j in range(i + 1):             # i+1 cartas en la columna i
                carta = mazo.sacar_carta()
                if j == i:                      # La última carta va boca arriba
                    carta.voltear()
                columna.append(carta)
            self.tableau.append(columna)

        # --- STOCK: Las cartas restantes (boca abajo) ---
        # Son todas las cartas que no se repartieron al tableau
        self.stock = mazo.cartas[:]    # Copia de todas las cartas restantes

        # --- WASTE: Pila de descarte (cartas del stock ya giradas) ---
        self.waste = []

        # --- FUNDACIONES: 4 pilas vacías, una por palo ---
        # El objetivo es llenarlas de A a K por cada palo
        # Las usamos como lista de listas: [[cartas♠], [cartas♥], [cartas♦], [cartas♣]]
        self.fundaciones = [[], [], [], []]

        # --- Estado de selección ---
        self.carta_seleccionada = None
        self.origen_seleccion   = None
        self.indice_seleccion   = None

        # --- Mensaje temporal en pantalla ---
        self.mensaje     = ""
        self.tiempo_msg  = 0

    # =========================================================================
    # LÓGICA DEL JUEGO
    # =========================================================================

    def puede_ir_a_fundacion(self, carta, indice_fundacion):
        """
        Verifica si una carta puede colocarse en una fundación específica.

        Reglas de las fundaciones:
        - Si la fundación está vacía, solo acepta un As (A).
        - Si tiene cartas, acepta la siguiente en valor del mismo palo.
          Ejemplo: Si la fundación tiene [A♥, 2♥], solo acepta 3♥.

        Retorna True si el movimiento es válido, False si no.
        """
        fundacion = self.fundaciones[indice_fundacion]

        if not fundacion:
            # Fundación vacía: solo acepta As
            return carta.valor == 'A'
        else:
            # Fundación con cartas: misma palo, valor consecutivo
            tope = fundacion[-1]   # [-1] es el último elemento de la lista
            return (carta.palo == tope.palo and
                    carta.valor_numerico() == tope.valor_numerico() + 1)

    def puede_ir_a_tableau(self, carta, columna_destino):
        """
        Verifica si una carta puede colocarse en una columna del tableau.

        Reglas del tableau:
        - Si la columna está vacía, solo acepta un Rey (K).
        - Si tiene cartas, acepta la siguiente en valor DESCENDENTE y COLOR ALTERNADO.
          Ejemplo: Sobre un 7♥ (rojo) puede ir un 6♠ o 6♣ (negro).

        Retorna True si el movimiento es válido, False si no.
        """
        if not columna_destino:
            # Columna vacía: solo acepta Rey
            return carta.valor == 'K'
        else:
            tope = columna_destino[-1]
            # Debe ser boca arriba, valor 1 menor, y color diferente
            return (tope.boca_arriba and
                    carta.valor_numerico() == tope.valor_numerico() - 1 and
                    carta.es_roja() != tope.es_roja())   # != significa "diferente"

    def verificar_victoria(self):
        """
        Verifica si el jugador ganó la partida.
        Se gana cuando las 4 fundaciones tienen 13 cartas cada una (A hasta K).
        """
        return all(len(f) == 13 for f in self.fundaciones)
        # all() retorna True solo si TODAS las condiciones son verdaderas

    def mostrar_mensaje(self, texto):
        """Guarda un mensaje temporal para mostrar en pantalla."""
        self.mensaje    = texto
        self.tiempo_msg = pygame.time.get_ticks()   # Tiempo actual en milisegundos

    # =========================================================================
    # MANEJO DE CLICS DEL MOUSE
    # =========================================================================

    def obtener_posicion_stock(self):
        """Retorna las coordenadas (x, y) donde se dibuja el stock."""
        return (MARGEN_X, MARGEN_Y)

    def obtener_posicion_waste(self):
        """Retorna las coordenadas (x, y) donde se dibuja el waste."""
        return (MARGEN_X + ANCHO_CARTA + ESPACIO_COLS, MARGEN_Y)

    def obtener_posicion_fundacion(self, i):
        """Retorna las coordenadas (x, y) de la fundación número i (0-3)."""
        x = MARGEN_X + (3 + i) * (ANCHO_CARTA + ESPACIO_COLS)
        return (x, MARGEN_Y)

    def obtener_posicion_columna(self, col):
        """Retorna las coordenadas (x, y) de inicio de la columna col (0-6)."""
        x = MARGEN_X + col * (ANCHO_CARTA + ESPACIO_COLS)
        y = MARGEN_Y + ALTO_CARTA + 40
        return (x, y)

    def carta_en_punto(self, mx, my):
        """
        Detecta qué carta está bajo el cursor del mouse en las coordenadas (mx, my).

        Retorna una tupla con:
        ('stock', None, None)          → si se hizo clic en el stock
        ('waste', carta, None)         → si se hizo clic en el waste
        ('fundacion', i, carta)        → si se hizo clic en la fundación i
        ('tableau', col, indice)       → si se hizo clic en columna col, carta indice
        (None, None, None)             → si no se hizo clic en ningún lugar válido
        """

        # --- ¿Se hizo clic en el STOCK? ---
        sx, sy = self.obtener_posicion_stock()
        if sx <= mx <= sx + ANCHO_CARTA and sy <= my <= sy + ALTO_CARTA:
            return ('stock', None, None)

        # --- ¿Se hizo clic en el WASTE? ---
        wx, wy = self.obtener_posicion_waste()
        if self.waste and wx <= mx <= wx + ANCHO_CARTA and wy <= my <= wy + ALTO_CARTA:
            return ('waste', self.waste[-1], None)

        # --- ¿Se hizo clic en alguna FUNDACIÓN? ---
        for i in range(4):
            fx, fy = self.obtener_posicion_fundacion(i)
            if fx <= mx <= fx + ANCHO_CARTA and fy <= my <= fy + ALTO_CARTA:
                carta = self.fundaciones[i][-1] if self.fundaciones[i] else None
                return ('fundacion', i, carta)

        # --- ¿Se hizo clic en el TABLEAU? ---
        for col in range(7):
            cx, cy = self.obtener_posicion_columna(col)
            columna = self.tableau[col]

            if not columna:
                # Columna vacía: verificamos el área vacía
                if cx <= mx <= cx + ANCHO_CARTA and cy <= my <= cy + ALTO_CARTA:
                    return ('tableau', col, 0)
                continue

            # Recorremos las cartas de la columna para ver cuál recibió el clic
            for idx, carta in enumerate(columna):
                # Calculamos la posición Y de esta carta específica
                y_carta = cy + idx * DESFASE_CARTA

                # La última carta tiene altura completa; las demás solo DESFASE_CARTA
                if idx == len(columna) - 1:
                    y_fin = y_carta + ALTO_CARTA
                else:
                    y_fin = y_carta + DESFASE_CARTA

                if cx <= mx <= cx + ANCHO_CARTA and y_carta <= my <= y_fin:
                    return ('tableau', col, idx)

        return (None, None, None)

    def manejar_clic(self, mx, my):
        """
        Procesa un clic del mouse en las coordenadas (mx, my).

        Esta es la función central de la interacción con el jugador.
        Sigue la lógica:
        1. Si no hay carta seleccionada → seleccionar carta
        2. Si hay carta seleccionada → intentar mover
        """

        zona, dato, extra = self.carta_en_punto(mx, my)

        # --- CLIC EN EL STOCK ---
        if zona == 'stock':
            if self.stock:
                # Sacamos la carta del stock y la ponemos en el waste (boca arriba)
                carta = self.stock.pop()
                carta.boca_arriba = True
                self.waste.append(carta)
            else:
                # Stock vacío: reciclamos el waste de vuelta al stock
                if self.waste:
                    self.stock = self.waste[::-1]   # [::-1] invierte la lista
                    for c in self.stock:
                        c.boca_arriba = False
                    self.waste = []
                    self.mostrar_mensaje("♻ Mazo reciclado")
            self.carta_seleccionada = None
            return

        # --- CLIC EN EL WASTE ---
        if zona == 'waste':
            if self.carta_seleccionada is None:
                # Seleccionamos la carta del tope del waste
                if self.waste:
                    self.carta_seleccionada = self.waste[-1]
                    self.origen_seleccion   = 'waste'
                    self.indice_seleccion   = None
            else:
                # Ya había una carta seleccionada, deseleccionamos
                self.carta_seleccionada = None
                self.origen_seleccion   = None
            return

        # --- CLIC EN UNA FUNDACIÓN ---
        if zona == 'fundacion':
            i = dato   # dato es el índice de la fundación

            if self.carta_seleccionada:
                # Intentamos mover la carta seleccionada a esta fundación
                if self.puede_ir_a_fundacion(self.carta_seleccionada, i):
                    self._colocar_en_fundacion(i)
                else:
                    self.mostrar_mensaje("❌ Movimiento no válido")
                    # Mantenemos la carta seleccionada para que el jugador intente otro destino
            return

        # --- CLIC EN EL TABLEAU ---
        if zona == 'tableau':
            col = dato    # dato es el número de columna (0-6)
            idx = extra   # extra es el índice de la carta dentro de la columna

            columna = self.tableau[col]

            if self.carta_seleccionada is None:
                # No hay selección: intentamos seleccionar esta carta
                if columna and idx < len(columna):
                    carta_objetivo = columna[idx]
                    if carta_objetivo.boca_arriba:
                        self.carta_seleccionada = carta_objetivo
                        self.origen_seleccion   = ('tableau', col)
                        self.indice_seleccion   = idx
                    else:
                        # Carta boca abajo: si es la última, la volteamos
                        if idx == len(columna) - 1:
                            carta_objetivo.voltear()
            else:
                # Clic en la misma carta seleccionada → cancelar selección
                if (isinstance(self.origen_seleccion, tuple) and
                        self.origen_seleccion == ('tableau', col) and
                        self.indice_seleccion == idx):
                    self.carta_seleccionada = None
                    self.origen_seleccion   = None
                    self.indice_seleccion   = None
                # Ya hay una carta seleccionada: intentamos moverla aquí
                elif self.puede_ir_a_tableau(self.carta_seleccionada, columna):
                    self._colocar_en_tableau(col)
                else:
                    # Movimiento inválido: mantenemos la selección para reintentar
                    self.mostrar_mensaje("❌ Movimiento no válido")
            return

        # Clic en zona vacía: deseleccionamos
        self.carta_seleccionada = None
        self.origen_seleccion   = None

    def _colocar_en_fundacion(self, indice_fund):
        """
        Mueve la carta seleccionada a la fundación indicada.
        (Función interna, por eso empieza con _)
        """
        carta = self.carta_seleccionada

        # Removemos la carta de su origen
        if self.origen_seleccion == 'waste':
            self.waste.pop()
        elif isinstance(self.origen_seleccion, tuple) and self.origen_seleccion[0] == 'tableau':
            col = self.origen_seleccion[1]
            self.tableau[col].pop()
            # Si quedan cartas en la columna, la última va boca arriba
            if self.tableau[col] and not self.tableau[col][-1].boca_arriba:
                self.tableau[col][-1].voltear()

        # Colocamos en la fundación
        self.fundaciones[indice_fund].append(carta)

        # Limpiamos la selección
        self.carta_seleccionada = None
        self.origen_seleccion   = None
        self.indice_seleccion   = None

    def _colocar_en_tableau(self, col_destino):
        """
        Mueve la carta (o grupo de cartas) seleccionada a la columna de destino.
        Se puede mover un grupo de cartas si se seleccionó una carta del medio.
        """

        if self.origen_seleccion == 'waste':
            # Solo se mueve una carta del waste
            cartas_a_mover = [self.waste.pop()]

        elif isinstance(self.origen_seleccion, tuple) and self.origen_seleccion[0] == 'tableau':
            col_origen = self.origen_seleccion[1]
            idx        = self.indice_seleccion

            # Tomamos todas las cartas desde idx hasta el final (grupo)
            cartas_a_mover = self.tableau[col_origen][idx:]
            self.tableau[col_origen] = self.tableau[col_origen][:idx]

            # Si quedan cartas, volteamos la última
            if self.tableau[col_origen] and not self.tableau[col_origen][-1].boca_arriba:
                self.tableau[col_origen][-1].voltear()
        else:
            self.carta_seleccionada = None
            return

        # Agregamos las cartas al destino
        self.tableau[col_destino].extend(cartas_a_mover)

        # Limpiamos la selección
        self.carta_seleccionada = None
        self.origen_seleccion   = None
        self.indice_seleccion   = None

    # =========================================================================
    # DIBUJO EN PANTALLA
    # =========================================================================

    def dibujar_zona_vacia(self, surface, x, y, texto=""):
        """Dibuja un rectángulo con borde punteado para indicar una zona vacía."""
        rect = pygame.Rect(x, y, ANCHO_CARTA, ALTO_CARTA)
        pygame.draw.rect(surface, GRIS_OSCURO, rect, width=2, border_radius=RADIO_BORDE)
        if texto:
            fuente = pygame.font.Font(None, 28)
            t = fuente.render(texto, True, GRIS_OSCURO)
            tx = x + (ANCHO_CARTA - t.get_width())  // 2
            ty = y + (ALTO_CARTA  - t.get_height()) // 2
            surface.blit(t, (tx, ty))

    def dibujar(self):
        """
        Dibuja TODA la pantalla del juego en cada fotograma.
        Esta función es el corazón visual del juego.
        """

        # 1) Fondo verde (tapete de mesa)
        self.ventana.fill(VERDE_MESA)

        # 2) --- STOCK ---
        sx, sy = self.obtener_posicion_stock()
        if self.stock:
            # Creamos una carta temporal para dibujar el dorso
            carta_dorso = Carta('', '')
            carta_dorso.boca_arriba = False
            carta_dorso.dibujar(self.ventana, sx, sy)
            # Número de cartas restantes
            fuente_mini = pygame.font.Font(None, 18)
            num = fuente_mini.render(str(len(self.stock)), True, BLANCO)
            self.ventana.blit(num, (sx + ANCHO_CARTA - 20, sy + 5))
        else:
            # Stock vacío: mostramos símbolo de reciclar
            self.dibujar_zona_vacia(self.ventana, sx, sy, "♻")

        # 3) --- WASTE ---
        wx, wy = self.obtener_posicion_waste()
        if self.waste:
            es_selec = (self.carta_seleccionada == self.waste[-1])
            self.waste[-1].dibujar(self.ventana, wx, wy, seleccionada=es_selec)
        else:
            self.dibujar_zona_vacia(self.ventana, wx, wy)

        # 4) --- FUNDACIONES ---
        # Símbolos de referencia para cada fundación
        simbolos_fund = ['♠', '♥', '♦', '♣']
        for i in range(4):
            fx, fy = self.obtener_posicion_fundacion(i)
            if self.fundaciones[i]:
                self.fundaciones[i][-1].dibujar(self.ventana, fx, fy)
            else:
                self.dibujar_zona_vacia(self.ventana, fx, fy, simbolos_fund[i])

        # 5) --- TABLEAU (las 7 columnas) ---
        for col in range(7):
            cx, cy = self.obtener_posicion_columna(col)
            columna = self.tableau[col]

            if not columna:
                self.dibujar_zona_vacia(self.ventana, cx, cy, "K")
            else:
                for idx, carta in enumerate(columna):
                    y_carta  = cy + idx * DESFASE_CARTA
                    es_selec = (self.carta_seleccionada is not None and
                                isinstance(self.origen_seleccion, tuple) and
                                self.origen_seleccion == ('tableau', col) and
                                idx >= self.indice_seleccion)
                    carta.dibujar(self.ventana, cx, y_carta, seleccionada=es_selec)

        # 6) --- ETIQUETAS INFORMATIVAS ---
        fuente_label = pygame.font.Font(None, 20)

        # Etiqueta del stock
        lbl = fuente_label.render("STOCK", True, BLANCO)
        self.ventana.blit(lbl, (sx, sy + ALTO_CARTA + 5))

        # Etiqueta del waste
        lbl = fuente_label.render("DESCARTE", True, BLANCO)
        self.ventana.blit(lbl, (wx, wy + ALTO_CARTA + 5))

        # Etiqueta de fundaciones
        lbl = fuente_label.render("FUNDACIONES", True, BLANCO)
        fx0, fy0 = self.obtener_posicion_fundacion(0)
        self.ventana.blit(lbl, (fx0, fy0 + ALTO_CARTA + 5))

        # 7) --- INSTRUCCIONES (parte inferior) ---
        fuente_inst = pygame.font.Font(None, 20)
        instruccion = ("Clic: seleccionar/mover  |  Stock: girar carta  |  "
                       "Stock vacío: reciclar  |  N: nueva partida  |  ESC: salir")
        inst = fuente_inst.render(instruccion, True, BLANCO)
        self.ventana.blit(inst, (10, ALTO_VENTANA - 25))

        # 8) --- MENSAJE TEMPORAL ---
        if self.mensaje:
            ahora = pygame.time.get_ticks()
            if ahora - self.tiempo_msg < 2000:   # Mostramos 2 segundos
                fuente_msg = pygame.font.Font(None, 36)
                msg = fuente_msg.render(self.mensaje, True, AMARILLO)
                mx_pos = (ANCHO_VENTANA - msg.get_width())  // 2
                self.ventana.blit(msg, (mx_pos, ALTO_VENTANA // 2))
            else:
                self.mensaje = ""

        # 9) --- PANTALLA DE VICTORIA ---
        if self.verificar_victoria():
            self._dibujar_victoria()

        # Actualizamos la pantalla (muestra todo lo dibujado)
        pygame.display.flip()

    def _dibujar_victoria(self):
        """Dibuja la pantalla de victoria con un mensaje especial."""
        # Overlay semitransparente
        overlay = pygame.Surface((ANCHO_VENTANA, ALTO_VENTANA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))   # Negro con 60% de opacidad
        self.ventana.blit(overlay, (0, 0))

        fuente_grande = pygame.font.Font(None, 72)
        fuente_normal = pygame.font.Font(None, 36)

        texto1 = fuente_grande.render("🎉 ¡GANASTE! 🎉", True, AMARILLO)
        texto2 = fuente_normal.render("Presiona N para jugar de nuevo", True, BLANCO)

        self.ventana.blit(texto1, ((ANCHO_VENTANA - texto1.get_width()) // 2,
                                    ALTO_VENTANA // 2 - 50))
        self.ventana.blit(texto2, ((ANCHO_VENTANA - texto2.get_width()) // 2,
                                    ALTO_VENTANA // 2 + 30))

    # =========================================================================
    # BUCLE PRINCIPAL DEL JUEGO
    # =========================================================================

    def ejecutar(self):
        """
        Bucle principal del juego (Game Loop).

        Un Game Loop es el corazón de cualquier videojuego. Se repite
        constantemente haciendo siempre lo mismo en este orden:
          1. Capturar eventos (teclado, mouse, cerrar ventana)
          2. Actualizar el estado del juego
          3. Dibujar la pantalla

        Este ciclo se repite a 60 FPS (fotogramas por segundo).
        """

        ejecutando = True

        while ejecutando:

            # --- PASO 1: Capturar eventos ---
            for evento in pygame.event.get():

                # El usuario cerró la ventana
                if evento.type == pygame.QUIT:
                    ejecutando = False

                # El usuario presionó una tecla
                elif evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_ESCAPE:
                        ejecutando = False          # ESC = salir
                    elif evento.key == pygame.K_n:
                        self.nueva_partida()        # N = nueva partida

                # El usuario hizo clic con el mouse
                elif evento.type == pygame.MOUSEBUTTONDOWN:
                    if evento.button == 1:          # Botón izquierdo
                        mx, my = evento.pos         # Posición del cursor
                        self.manejar_clic(mx, my)

            # --- PASO 2: (La lógica ya se actualiza en manejar_clic) ---

            # --- PASO 3: Dibujar ---
            self.dibujar()

            # Limitamos a 60 FPS para no consumir toda la CPU
            self.reloj.tick(60)

        # Cuando salimos del bucle, cerramos Pygame limpiamente
        pygame.quit()
        sys.exit()


# =============================================================================
# [5] FUNCIÓN PRINCIPAL (PUNTO DE ENTRADA)
# =============================================================================

def main():
    """
    Punto de entrada del programa.

    En Python, cuando ejecutamos un archivo, el intérprete busca
    el bloque 'if __name__ == "__main__"' para saber dónde empezar.
    Colocamos la lógica de inicio aquí por buenas prácticas.
    """
    # Creamos el juego (esto inicializa todo)
    juego = Juego()

    # Iniciamos el bucle principal
    juego.ejecutar()


# Este bloque especial asegura que main() solo se ejecute cuando
# corremos ESTE archivo directamente, no si alguien lo importa como módulo.
if __name__ == "__main__":
    main()


# =============================================================================
# FIN DEL ARCHIVO
# =============================================================================
#
#  RESUMEN DE LO QUE APRENDISTE EN ESTE CÓDIGO:
#  ─────────────────────────────────────────────
#  ✅ Clases y objetos (Carta, Mazo, Juego)
#  ✅ Métodos de instancia (__init__, __repr__, etc.)
#  ✅ Listas y operaciones sobre listas (append, pop, extend)
#  ✅ Comprensión de listas (list comprehensions)
#  ✅ Condicionales (if/elif/else)
#  ✅ Bucles (for, while)
#  ✅ Funciones y parámetros
#  ✅ Constantes y buenas prácticas de nomenclatura
#  ✅ Pygame: ventana, eventos, dibujo, colores, fuentes
#  ✅ Game Loop (bucle de juego)
#  ✅ Manejo de eventos de mouse y teclado
#
#  ¡Sigue explorando y modificando este código para aprender más! 🚀
# =============================================================================
