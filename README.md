## **Documentación completa del código:**

### **Importaciones y configuración inicial:**
- `pygame`: Librería para crear juegos
- `random`: Para generar posiciones aleatorias de comida
- `sys`: Para manejar la salida del programa
- Constantes de tamaño, velocidad y colores

### **Clase Gusanito:**
- **`__init__`**: Inicializa el gusanito en el centro con dirección derecha
- **`mover()`**: Mueve el gusanito, verifica colisiones con paredes y consigo mismo
- **`cambiar_direccion()`**: Cambia dirección evitando movimiento hacia atrás
- **`comer()`**: Marca que debe crecer
- **`dibujar()`**: Dibuja cabeza verde y cuerpo azul

### **Clase Comida:**
- **`__init__`**: Genera posición aleatoria
- **`generar_posicion()`**: Calcula coordenadas válidas en la grilla
- **`dibujar()`**: Dibuja cuadro rojo

### **Clase Juego:**
- **`__init__`**: Crea ventana, reloj, objetos del juego y fuente de texto
- **`manejar_eventos()`**: Procesa teclas (flechas, R, ESC)
- **`actualizar()`**: Mueve gusanito, verifica si come comida
- **`dibujar()`**: Dibuja todo en pantalla (gusanito, comida, texto)
- **`reiniciar()`**: Resetea juego completo
- **`ejecutar()`**: Bucle principal del juego

### **Programa principal:**
- Verifica si se ejecuta directamente y crea/ejecuta el juego
