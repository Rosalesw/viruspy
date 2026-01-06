#ayudame a hacer un script en Python que trate de una bola siguiendo el cursor del Maus y que cada vez que choque con el cursor se multiplique hasta un límite de 20, el script debe correr fuera de la ventana, por ejemplo si entro a Chrome que siga funcionando y si cierro el vs code que siga funcionando con un límite de 20
import pygame
import sys
import math
from pygame.locals import *

# Inicializar Pygame
pygame.init()

# Configuración de la ventana
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT), NOFRAME)
pygame.display.set_caption("Bolas siguiendo el cursor")

# Colores
BLACK = (0, 0, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Configuración
BALL_RADIUS = 15
BALL_SPEED = 3
MAX_BALLS = 20
COLLISION_DISTANCE = BALL_RADIUS * 2

class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = BALL_RADIUS
        self.color = RED
    
    def move_towards(self, target_x, target_y):
        # Calcular la dirección hacia el objetivo
        dx = target_x - self.x
        dy = target_y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 0:
            # Normalizar y aplicar velocidad
            self.x += (dx / distance) * BALL_SPEED
            self.y += (dy / distance) * BALL_SPEED
    
    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)
    
    def distance_to(self, x, y):
        return math.sqrt((self.x - x)**2 + (self.y - y)**2)

# Lista de bolas
balls = [Ball(WIDTH // 2, HEIGHT // 2)]

# Reloj para controlar FPS
clock = pygame.time.Clock()

# Variable para evitar multiplicaciones múltiples
collision_cooldown = 0

# Bucle principal
running = True
while running:
    # Eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        elif event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False
    
    # Obtener posición del mouse
    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    # Limpiar pantalla
    screen.fill(BLACK)
    
    # Actualizar cooldown
    if collision_cooldown > 0:
        collision_cooldown -= 1
    
    # Mover y dibujar bolas
    for ball in balls:
        ball.move_towards(mouse_x, mouse_y)
        ball.draw(screen)
    
    # Verificar colisiones con el cursor
    if collision_cooldown == 0 and len(balls) < MAX_BALLS:
        for ball in balls[:]:  # Iterar sobre una copia
            if ball.distance_to(mouse_x, mouse_y) < COLLISION_DISTANCE:
                # Crear nueva bola en posición aleatoria cercana
                import random
                offset_x = random.randint(-100, 100)
                offset_y = random.randint(-100, 100)
                new_x = max(BALL_RADIUS, min(WIDTH - BALL_RADIUS, ball.x + offset_x))
                new_y = max(BALL_RADIUS, min(HEIGHT - BALL_RADIUS, ball.y + offset_y))
                
                balls.append(Ball(new_x, new_y))
                collision_cooldown = 30  # Cooldown de 30 frames
                break
    
    # Mostrar contador
    font = pygame.font.Font(None, 36)
    text = font.render(f"Bolas: {len(balls)}/{MAX_BALLS}", True, WHITE)
    screen.blit(text, (10, 10))
    
    # Actualizar pantalla
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
