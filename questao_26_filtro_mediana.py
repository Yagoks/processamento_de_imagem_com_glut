"""
Questão 26 - ENADE 2017
Demonstração simples de ruído sal e pimenta e filtro da mediana.

Requisitos:
pip install PyOpenGL PyOpenGL_accelerate numpy
"""

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import numpy as np
import random
import sys

LARGURA_JANELA = 900
ALTURA_JANELA = 400
TAMANHO_IMAGEM = 220

imagem_original = None
imagem_com_ruido = None
imagem_filtrada = None


def escrever_texto(x, y, texto):
    glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(x, y)
    for letra in texto:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(letra))


def criar_imagem_base():
    imagem = np.zeros((TAMANHO_IMAGEM, TAMANHO_IMAGEM), dtype=np.uint8)

    for y in range(TAMANHO_IMAGEM):
        for x in range(TAMANHO_IMAGEM):
            imagem[y, x] = int((x / TAMANHO_IMAGEM) * 180)

    imagem[60:170, 60:170] = 210

    centro_x = 110
    centro_y = 110
    raio = 45

    for y in range(TAMANHO_IMAGEM):
        for x in range(TAMANHO_IMAGEM):
            if (x - centro_x) ** 2 + (y - centro_y) ** 2 <= raio ** 2:
                imagem[y, x] = 70

    return imagem


def adicionar_ruido_sal_e_pimenta(imagem):
    imagem_saida = imagem.copy()
    quantidade_ruido = int(TAMANHO_IMAGEM * TAMANHO_IMAGEM * 0.08)

    for _ in range(quantidade_ruido):
        x = random.randint(0, TAMANHO_IMAGEM - 1)
        y = random.randint(0, TAMANHO_IMAGEM - 1)

        if random.random() < 0.5:
            imagem_saida[y, x] = 0
        else:
            imagem_saida[y, x] = 255

    return imagem_saida


def aplicar_filtro_mediana(imagem):
    imagem_saida = np.zeros_like(imagem)
    imagem_pad = np.pad(imagem, 1, mode='edge')

    for y in range(TAMANHO_IMAGEM):
        for x in range(TAMANHO_IMAGEM):
            vizinhanca = imagem_pad[y:y + 3, x:x + 3]
            imagem_saida[y, x] = np.median(vizinhanca)

    return imagem_saida


def desenhar_imagem(imagem, x, y):
    imagem_flipada = np.flipud(imagem)
    imagem_rgb = np.dstack((imagem_flipada, imagem_flipada, imagem_flipada))
    imagem_rgb = np.ascontiguousarray(imagem_rgb, dtype=np.uint8)
    glRasterPos2f(x, y)
    glDrawPixels(TAMANHO_IMAGEM, TAMANHO_IMAGEM, GL_RGB, GL_UNSIGNED_BYTE, imagem_rgb)


def desenhar_tela():
    glClear(GL_COLOR_BUFFER_BIT)

    desenhar_imagem(imagem_original, 40, 120)
    desenhar_imagem(imagem_com_ruido, 340, 120)
    desenhar_imagem(imagem_filtrada, 640, 120)

    escrever_texto(70, 90, "Original")
    escrever_texto(345, 90, "Ruido sal e pimenta")
    escrever_texto(650, 90, "Filtro da mediana")

    escrever_texto(40, 360, "Questao 26 - Filtro da Mediana")
    escrever_texto(40, 35, "ESC - sair")

    glutSwapBuffers()


def teclado(tecla, x, y):
    if tecla == b'\x1b':
        glutLeaveMainLoop()


def iniciar():
    global imagem_original, imagem_com_ruido, imagem_filtrada

    imagem_original = criar_imagem_base()
    imagem_com_ruido = adicionar_ruido_sal_e_pimenta(imagem_original)
    imagem_filtrada = aplicar_filtro_mediana(imagem_com_ruido)

    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(LARGURA_JANELA, ALTURA_JANELA)
    glutCreateWindow(b"Questao 26 - Filtro da Mediana")

    glClearColor(0.12, 0.12, 0.12, 1.0)
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, LARGURA_JANELA, 0, ALTURA_JANELA)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glutDisplayFunc(desenhar_tela)
    glutKeyboardFunc(teclado)

    glutMainLoop()


if __name__ == "__main__":
    iniciar()
