import pygame
import random

pygame.init()

ANCHO = 800
ALTO = 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de dinosaurio")

reloj = pygame.time.Clock()

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)

dino = pygame.Rect(100, 300, 40, 50)
velocidad_y = 0
gravedad = 1
saltando = False

obstaculo = pygame.Rect(800, 320, 30, 30)
velocidad_obstaculo = 7

ejecutando = True

while ejecutando:
    reloj.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and not saltando:
                velocidad_y = -15
                saltando = True

    velocidad_y += gravedad
    dino.y += velocidad_y

    if dino.y >= 300:
        dino.y = 300
        velocidad_y = 0
        saltando = False

    obstaculo.x -= velocidad_obstaculo

    if obstaculo.x < 0:
        obstaculo.x = ANCHO + random.randint(100, 400)

    if dino.colliderect(obstaculo):
        print("¡Has perdido!")
        ejecutando = False

    pantalla.fill(BLANCO)

    pygame.draw.rect(pantalla, NEGRO, dino)
    pygame.draw.rect(pantalla, VERDE, obstaculo)

    pygame.draw.line(pantalla, NEGRO, (0, 350), (ANCHO, 350), 3)

    pygame.display.flip()

pygame.quit()


