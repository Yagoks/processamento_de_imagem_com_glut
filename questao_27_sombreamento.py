"""
Questão 27 - ENADE 2017
Demonstração simples de Flat Shading e Smooth Shading.

Requisitos:
pip install PyOpenGL PyOpenGL_accelerate numpy
"""

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import sys

LARGURA_JANELA = 900
ALTURA_JANELA = 500

angulo = 0.0


def escrever_texto(x, y, texto):
    glPushAttrib(GL_ENABLE_BIT)
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)

    glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(x, y)

    for letra in texto:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(letra))

    glPopAttrib()


def configurar_luz():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    glLightfv(GL_LIGHT0, GL_POSITION, (2.0, 3.0, 5.0, 1.0))
    glLightfv(GL_LIGHT0, GL_AMBIENT, (0.2, 0.2, 0.2, 1.0))
    glLightfv(GL_LIGHT0, GL_DIFFUSE, (0.9, 0.2, 0.2, 1.0))
    glLightfv(GL_LIGHT0, GL_SPECULAR, (1.0, 1.0, 1.0, 1.0))

    glMaterialfv(GL_FRONT, GL_AMBIENT, (0.2, 0.0, 0.0, 1.0))
    glMaterialfv(GL_FRONT, GL_DIFFUSE, (0.9, 0.1, 0.1, 1.0))
    glMaterialfv(GL_FRONT, GL_SPECULAR, (1.0, 1.0, 1.0, 1.0))
    glMaterialf(GL_FRONT, GL_SHININESS, 64.0)


def desenhar_esfera_flat():
    glShadeModel(GL_FLAT)
    glutSolidSphere(1.2, 16, 16)


def desenhar_esfera_smooth():
    glShadeModel(GL_SMOOTH)
    glutSolidSphere(1.2, 40, 40)


def desenhar_textos():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, LARGURA_JANELA, 0, ALTURA_JANELA)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    escrever_texto(40, 455, "Questao 27 - Flat Shading x Smooth Shading")
    escrever_texto(205, 95, "Flat Shading")
    escrever_texto(585, 95, "Smooth Shading")
    escrever_texto(40, 45, "Flat mostra faces mais marcadas. Smooth suaviza a aparencia da esfera.")
    escrever_texto(40, 20, "ESC - sair")


def desenhar_tela():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, LARGURA_JANELA / ALTURA_JANELA, 0.1, 50.0)

    glMatrixMode(GL_MODELVIEW)

    glLoadIdentity()
    gluLookAt(0, 0, 7, 0, 0, 0, 0, 1, 0)
    glTranslatef(-2.0, 0.2, 0.0)
    glRotatef(angulo, 0, 1, 0)
    desenhar_esfera_flat()

    glLoadIdentity()
    gluLookAt(0, 0, 7, 0, 0, 0, 0, 1, 0)
    glTranslatef(2.0, 0.2, 0.0)
    glRotatef(angulo, 0, 1, 0)
    desenhar_esfera_smooth()

    desenhar_textos()

    glutSwapBuffers()


def teclado(tecla, x, y):
    if tecla == b'\x1b':
        glutLeaveMainLoop()


def redimensionar(largura, altura):
    global LARGURA_JANELA, ALTURA_JANELA
    LARGURA_JANELA = max(largura, 1)
    ALTURA_JANELA = max(altura, 1)
    glViewport(0, 0, LARGURA_JANELA, ALTURA_JANELA)


def atualizar():
    global angulo
    angulo = (angulo + 0.4) % 360
    glutPostRedisplay()


def iniciar():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(LARGURA_JANELA, ALTURA_JANELA)
    glutCreateWindow(b"Questao 27 - Flat x Smooth")

    glClearColor(0.12, 0.12, 0.12, 1.0)
    glEnable(GL_DEPTH_TEST)
    configurar_luz()

    glutDisplayFunc(desenhar_tela)
    glutKeyboardFunc(teclado)
    glutReshapeFunc(redimensionar)
    glutIdleFunc(atualizar)

    glutMainLoop()


if __name__ == "__main__":
    iniciar()
