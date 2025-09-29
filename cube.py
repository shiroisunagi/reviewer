import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


vertices = (
    (1, 1, 1),
    (1, 1, -1),
    (1, -1, -1),
    (1, -1, 1),
    (-1, 1, 1),
    (-1, -1, -1),
    (-1, -1, 1),
    (-1, 1, -1)
)


# Fixed face definitions to ensure proper cube structure
faces = (
    (0, 1, 2, 3),  # Right face
    (4, 7, 5, 6),  # Left face  
    (0, 4, 6, 3),  # Front face
    (1, 2, 5, 7),  # Back face
    (0, 1, 7, 4),  # Top face
    (3, 2, 5, 6)   # Bottom face
)


# Updated colors: pink, blue, green, silver, violet, peach
colors = (
    (1.0, 0.75, 0.8),  # Pink
    (0.0, 0.5, 1.0),   # Blue
    (0.0, 0.8, 0.0),   # Green
    (0.75, 0.75, 0.75), # Silver
    (0.8, 0.0, 0.8),   # Violet
    (1.0, 0.8, 0.6)    # Peach
)

def draw_cube():
    glBegin(GL_QUADS)  # Changed from GL_TRIANGLES to GL_QUADS for solid faces
    for i, face in enumerate(faces):
        glColor3fv(colors[i])  
        for vertex in face:
            glVertex3fv(vertices[vertex])
    glEnd()


pygame.init()
display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("04 Lab 1 - Bautista Romel Carlos")


glEnable(GL_DEPTH_TEST)


gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
glTranslatef(0, 0, -7)
glScalef(0.5, 0.5, 0.5)  


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:  
                glTranslatef(-0.2, 0, 0)
            if event.key == pygame.K_d:  
                glTranslatef(0.2, 0, 0)
            if event.key == pygame.K_w:  
                glTranslatef(0, 0.2, 0)
            if event.key == pygame.K_s:  
                glTranslatef(0, -0.2, 0)
            if event.key == pygame.K_q:  
                glTranslatef(0, 0, 0.2)
            if event.key == pygame.K_e:  
                glTranslatef(0, 0, -0.2)
            if event.key == pygame.K_LEFT:  
                glRotatef(5, 0, 1, 0)
            if event.key == pygame.K_RIGHT:  
                glRotatef(-5, 0, 1, 0)
            if event.key == pygame.K_UP:  
                glRotatef(5, 1, 0, 0)
            if event.key == pygame.K_DOWN:  
                glRotatef(-5, 1, 0, 0)

    
    glRotatef(1, 1, 1, 0)  

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    draw_cube()
    pygame.display.flip()
    pygame.time.wait(15)