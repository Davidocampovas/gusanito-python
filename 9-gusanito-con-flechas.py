import pygame  # Importar la librería pygame para crear el juego
import random  # Importar random para generar posiciones aleatorias de la comida
import sys     # Importar sys para manejar la salida del programa

# Inicializar pygame - necesario antes de usar cualquier función de pygame
pygame.init()

# Configuración del juego - definir constantes globales
ANCHO = 800        # Ancho de la ventana del juego en píxeles
ALTO = 600         # Alto de la ventana del juego en píxeles
TAMAÑO_CELDA = 20  # Tamaño de cada celda del gusanito y comida en píxeles
VELOCIDAD = 10     # Velocidad del juego (frames por segundo)

# Colores en formato RGB (Red, Green, Blue) - cada valor va de 0 a 255
NEGRO = (0, 0, 0)       # Color negro para el fondo
VERDE = (0, 255, 0)     # Color verde para la cabeza del gusanito
ROJO = (255, 0, 0)      # Color rojo para la comida
BLANCO = (255, 255, 255) # Color blanco para el texto
AZUL = (0, 0, 255)      # Color azul para el cuerpo del gusanito

class Gusanito:  # Clase que representa al gusanito del juego
    def __init__(self):  # Constructor - inicializa el gusanito
        # Crear el cuerpo del gusanito como lista de tuplas (x, y)
        # Empezar en el centro de la pantalla
        self.cuerpo = [(ANCHO // 2, ALTO // 2)]  # // es división entera
        # Dirección inicial: moverse hacia la derecha (x positivo, y = 0)
        self.direccion = (TAMAÑO_CELDA, 0)  # Empezar moviéndose hacia la derecha
        # Bandera para indicar si el gusanito debe crecer en el siguiente movimiento
        self.crecer = False
    
    def mover(self):  # Método para mover el gusanito
        # Obtener la posición actual de la cabeza (primer elemento del cuerpo)
        cabeza_x, cabeza_y = self.cuerpo[0]
        # Calcular la nueva posición de la cabeza sumando la dirección
        nueva_cabeza = (cabeza_x + self.direccion[0], cabeza_y + self.direccion[1])
        
        # Verificar colisión con paredes - si choca, el juego termina
        if (nueva_cabeza[0] < 0 or nueva_cabeza[0] >= ANCHO or 
            nueva_cabeza[1] < 0 or nueva_cabeza[1] >= ALTO):
            return False  # Retornar False indica que el juego debe terminar
        
        # Verificar colisión consigo mismo - si choca con su propio cuerpo
        if nueva_cabeza in self.cuerpo:
            return False  # Retornar False indica que el juego debe terminar
        
        # Agregar la nueva cabeza al inicio del cuerpo
        self.cuerpo.insert(0, nueva_cabeza)
        
        # Si no debe crecer, eliminar la cola (último elemento)
        if not self.crecer:
            self.cuerpo.pop()  # pop() sin argumentos elimina el último elemento
        else:
            # Si debe crecer, mantener el tamaño actual y resetear la bandera
            self.crecer = False
        
        return True  # Retornar True indica que el movimiento fue exitoso
    
    def cambiar_direccion(self, nueva_direccion):  # Método para cambiar la dirección
        # Evitar que el gusanito se mueva hacia atrás (muerte instantánea)
        # Multiplicar por -1 para obtener la dirección opuesta
        if (nueva_direccion[0] * -1, nueva_direccion[1] * -1) != self.direccion:
            self.direccion = nueva_direccion  # Cambiar la dirección solo si es válida
    
    def comer(self):  # Método llamado cuando el gusanito come comida
        self.crecer = True  # Marcar que debe crecer en el siguiente movimiento
    
    def dibujar(self, pantalla):  # Método para dibujar el gusanito en pantalla
        # Recorrer cada segmento del cuerpo con enumerate para obtener índice
        for i, segmento in enumerate(self.cuerpo):
            # La cabeza (índice 0) es verde, el resto del cuerpo es azul
            color = VERDE if i == 0 else AZUL  # Cabeza verde, cuerpo azul
            # Dibujar un rectángulo para cada segmento del cuerpo
            pygame.draw.rect(pantalla, color, 
                           (segmento[0], segmento[1], TAMAÑO_CELDA, TAMAÑO_CELDA))

class Comida:  # Clase que representa la comida del juego
    def __init__(self):  # Constructor - inicializa la comida
        # Generar una posición aleatoria para la comida
        self.posicion = self.generar_posicion()
    
    def generar_posicion(self):  # Método para generar posición aleatoria
        # Calcular cuántas celdas caben horizontalmente
        # Restar TAMAÑO_CELDA para evitar que aparezca fuera de la pantalla
        x = random.randint(0, (ANCHO - TAMAÑO_CELDA) // TAMAÑO_CELDA) * TAMAÑO_CELDA
        # Calcular cuántas celdas caben verticalmente
        y = random.randint(0, (ALTO - TAMAÑO_CELDA) // TAMAÑO_CELDA) * TAMAÑO_CELDA
        return (x, y)  # Retornar tupla con coordenadas (x, y)
    
    def dibujar(self, pantalla):  # Método para dibujar la comida en pantalla
        # Dibujar un rectángulo rojo en la posición de la comida
        pygame.draw.rect(pantalla, ROJO, 
                        (self.posicion[0], self.posicion[1], TAMAÑO_CELDA, TAMAÑO_CELDA))

class Juego:  # Clase principal que maneja todo el juego
    def __init__(self):  # Constructor - inicializa el juego
        # Crear la ventana del juego con el tamaño especificado
        self.pantalla = pygame.display.set_mode((ANCHO, ALTO))
        # Establecer el título de la ventana
        pygame.display.set_caption("Gusanito con Flechas")
        # Crear objeto reloj para controlar la velocidad del juego
        self.reloj = pygame.time.Clock()
        # Crear instancia del gusanito
        self.gusanito = Gusanito()
        # Crear instancia de la comida
        self.comida = Comida()
        # Inicializar puntuación en 0
        self.puntuacion = 0
        # Crear fuente para mostrar texto en pantalla
        self.fuente = pygame.font.Font(None, 36)  # None usa fuente por defecto, 36 es el tamaño
    
    def manejar_eventos(self):  # Método para manejar eventos del teclado y ventana
        # Obtener todos los eventos pendientes
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:  # Si se cierra la ventana
                return False  # Terminar el juego
            
            if evento.type == pygame.KEYDOWN:  # Si se presiona una tecla
                if evento.key == pygame.K_UP:  # Flecha hacia arriba
                    # Cambiar dirección hacia arriba (x=0, y negativo)
                    self.gusanito.cambiar_direccion((0, -TAMAÑO_CELDA))
                elif evento.key == pygame.K_DOWN:  # Flecha hacia abajo
                    # Cambiar dirección hacia abajo (x=0, y positivo)
                    self.gusanito.cambiar_direccion((0, TAMAÑO_CELDA))
                elif evento.key == pygame.K_LEFT:  # Flecha hacia la izquierda
                    # Cambiar dirección hacia la izquierda (x negativo, y=0)
                    self.gusanito.cambiar_direccion((-TAMAÑO_CELDA, 0))
                elif evento.key == pygame.K_RIGHT:  # Flecha hacia la derecha
                    # Cambiar dirección hacia la derecha (x positivo, y=0)
                    self.gusanito.cambiar_direccion((TAMAÑO_CELDA, 0))
                elif evento.key == pygame.K_r:  # Tecla R para reiniciar
                    # Reiniciar juego con R
                    self.reiniciar()
        
        return True  # Continuar el juego
    
    def actualizar(self):  # Método para actualizar la lógica del juego
        # Intentar mover el gusanito, si falla el juego termina
        if not self.gusanito.mover():
            return False  # Terminar el juego
        
        # Verificar si el gusanito comió la comida
        # Comparar posición de la cabeza con posición de la comida
        if self.gusanito.cuerpo[0] == self.comida.posicion:
            self.gusanito.comer()  # Hacer que el gusanito crezca
            self.comida = Comida()  # Crear nueva comida en posición aleatoria
            self.puntuacion += 10  # Aumentar puntuación en 10 puntos
        
        return True  # Continuar el juego
    
    def dibujar(self):  # Método para dibujar todo en pantalla
        # Llenar la pantalla con color negro
        self.pantalla.fill(NEGRO)
        
        # Dibujar gusanito y comida
        self.gusanito.dibujar(self.pantalla)
        self.comida.dibujar(self.pantalla)
        
        # Dibujar puntuación en la esquina superior izquierda
        texto_puntuacion = self.fuente.render(f"Puntuación: {self.puntuacion}", True, BLANCO)
        self.pantalla.blit(texto_puntuacion, (10, 10))  # blit() dibuja texto en pantalla
        
        # Dibujar instrucciones en la parte inferior
        instrucciones = [
            "Usa las flechas para mover el gusanito",
            "Presiona R para reiniciar",
            "Presiona ESC para salir"
        ]
        
        # Dibujar cada instrucción en una línea diferente
        for i, instruccion in enumerate(instrucciones):
            # Crear fuente más pequeña para las instrucciones
            texto = pygame.font.Font(None, 24).render(instruccion, True, BLANCO)
            # Dibujar cada instrucción con espaciado vertical
            self.pantalla.blit(texto, (10, ALTO - 80 + i * 25))
        
        # Actualizar la pantalla para mostrar todos los cambios
        pygame.display.flip()
    
    def reiniciar(self):  # Método para reiniciar el juego
        # Crear nuevo gusanito
        self.gusanito = Gusanito()
        # Crear nueva comida
        self.comida = Comida()
        # Resetear puntuación a 0
        self.puntuacion = 0
    
    def ejecutar(self):  # Método principal que ejecuta el bucle del juego
        ejecutando = True  # Variable para controlar el bucle principal
        
        while ejecutando:  # Bucle principal del juego
            # Manejar eventos (teclado, ventana)
            ejecutando = self.manejar_eventos()
            
            if ejecutando:  # Si el juego debe continuar
                # Actualizar lógica del juego
                ejecutando = self.actualizar()
                # Dibujar todo en pantalla
                self.dibujar()
                # Controlar velocidad del juego (FPS)
                self.reloj.tick(VELOCIDAD)
        
        # Salir del juego
        pygame.quit()  # Cerrar pygame
        sys.exit()  # Salir del programa

if __name__ == "__main__":  # Verificar si el archivo se ejecuta directamente
    # Crear instancia del juego
    juego = Juego()
    # Ejecutar el juego (iniciar el bucle principal)
    juego.ejecutar()
