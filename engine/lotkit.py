"""Aides pour ecrire un lot : couleurs et raccourcis de cartes.
Utilisation en tete d'un fichier lot : from lotkit import *"""
CY = (0, 225, 255)
MG = (255, 60, 200)
VI = (170, 95, 255)
RD = (255, 72, 92)
AM = (255, 190, 40)
GR = (70, 255, 110)
BL = (70, 165, 255)
GD = (255, 214, 60)


def L(*lines, **kw):
    return dict(kind="lines", lines=list(lines), **kw)


def N(v1, **kw):
    return dict(kind="num", v1=v1, **kw)


