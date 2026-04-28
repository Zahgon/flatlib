"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    

    This module implements the Temperament Traditional 
    Protocol.

    The Temperament protocol returns the temperament 
    scores given the characteristics of the objects 
    and other things which affects the Asc, the Moon 
    and the Sun Season.
    
"""

from flatlib import const, dignities
from flatlib import aspects
from flatlib import props
from flatlib.dignities import essential

# Temperament factors
ASC_SIGN = 'Asc Sign'
ASC_RULER = 'Asc Ruler'
ASC_RULER_SIGN = 'Asc Ruler Sign'
HOUSE1_PLANETS_IN = 'Planets in House1'
ASC_PLANETS_CONJ = 'Planets conj Asc'
ASC_PLANETS_ASP = 'Planets asp Asc'
MOON_SIGN = 'Moon Sign'
MOON_PHASE = 'Moon Phase'
MOON_DISPOSITOR_SIGN = 'Moon Dispositor Sign'
MOON_PLANETS_CONJ = 'Planets conj Moon'
MOON_PLANETS_ASP = 'Planets asp Moon'
SUN_SEASON = 'Sun season'

# Modifier factors
MOD_ASC = 'Asc'
MOD_ASC_RULER = 'Asc Ruler'
MOD_MOON = 'Moon'


# === Computation of factors === #

def singleFactor(factors, chart, factor, obj, aspect=None):
    """" Single factor for the table. """
    pass


def modifierFactor(chart, factor, factorObj, otherObj, aspList):
    """ Computes a factor for a modifier. """
    pass


# === Temperament factors and modifiers === #

def getFactors(chart):
    """ Returns the factors for the temperament. """
    pass


def getModifiers(chart):
    """ Returns the factors of the temperament modifiers. """
    pass


def scores(factors):
    """ Computes the score of temperaments
    and elements.
    
    """
    pass


# --------------------- #
#   Temperament Class   #
# --------------------- #

class Temperament:
    """ This class represents the calculation
    of the temperament of a chart.
    
    """

    def __init__(self, chart):
        self.chart = chart

    def getFactors(self):
        """ Returns the list of temperament factors. """
        pass

    def getModifiers(self):
        """ Returns the list of temperament modifiers. """
        pass

    def getScore(self):
        """ Returns the temperament and qualitiy scores. """
        pass
