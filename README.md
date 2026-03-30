# Solitario Klondike

Juego de Solitario Klondike clásico desarrollado en Python con Pygame.

## Requisitos

- Python 3.7 o superior
- Pygame

```bash
pip install pygame
```

## Ejecutar

```bash
python solitario_klondike.py
```

## Controles

| Acción | Control |
|--------|---------|
| Seleccionar / mover carta | Clic izquierdo |
| Nueva partida | `N` |
| Salir | `ESC` |

## Estructura del código

El juego vive en un solo archivo `solitario_klondike.py`, organizado en secciones:

1. Importaciones y constantes
2. Clase `Carta` — representa cada carta individual
3. Clase `Mazo` — maneja la baraja completa
4. Clase `Juego` — contiene toda la lógica del juego
5. Función `main` — punto de entrada del programa

## Archivos

- `solitario_klondike.py` — código fuente del juego
- `analisis_solitario.txt` — documento sobre los beneficios cognitivos del Solitario Klondike (pensado para estudiantes de programación)
