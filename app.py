#Valdez Romero Sebastian Alejandro
#06IDPRMA
from p5 import *
from classes.clases import *
from models.models import Ventana

MAX_WIDTH = 800
MAX_HEIGHT = 700
ventana1 = None

def setup():
    global ventana1
    size(MAX_WIDTH, MAX_HEIGHT)

    #Se usa en decimales 1.0,2.0.3.0 etc
    ventana1 = Ventana(2.0)
   

def draw():
    background(220)
    ventana1.dibujar()

run()