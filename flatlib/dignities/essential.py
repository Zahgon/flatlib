"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)


    This module provides useful functions for handling
    essential dignities. It provides easy access to an
    essential dignity table, functions for retrieving
    information from the table and to compute scores and
    almutems.

"""

from . import tables
from flatlib import const

# Face variants
CHALDEAN_FACES = 'Chaldean Faces'
TRIPLICITY_FACES = 'Triplicity Faces'

# Term variants
EGYPTIAN_TERMS = 'Egyptian Terms'
TETRABIBLOS_TERMS = 'Tetrabiblos Terms'
LILLY_TERMS = 'Lilly Terms'

# Defaults
FACES = tables.CHALDEAN_FACES
TERMS = tables.EGYPTIAN_TERMS
TABLE = tables.ESSENTIAL_DIGNITIES


def setFaces(variant):
    """
    Sets the default faces variant

    """
    pass


def setTerms(variant):
    """
    Sets the default terms of the Dignities
    table.

    """
    pass


# === Table properties === #

def ruler(sign):
    """ Returns the ruler of the sign. """
    pass


def exalt(sign):
    """ Returns the exaltation. """
    pass


def exaltDeg(sign):
    """ Returns the exaltation degree. """
    pass


def dayTrip(sign):
    """ Returns the diurnal triplicity. """
    pass


def nightTrip(sign):
    """ Returns the nocturnal triplicity. """
    pass


def partTrip(sign):
    """ Returns the participant triplicity. """
    pass


def exile(sign):
    """ Returns the exile. """
    pass


def fall(sign):
    """ Returns the fall. """
    pass


def fallDeg(sign):
    """ Returns the fall degree. """
    pass


def term(sign, lon):
    """ Returns the term for a sign and longitude. """
    pass


def face(sign, lon):
    """ Returns the face for a sign and longitude. """
    pass


# === Complex properties === #

def getInfo(sign, lon):
    """ Returns the complete essential dignities
    for a sign and longitude.

    """
    pass


def isPeregrine(ID, sign, lon):
    """ Returns if an object is peregrine
    on a sign and longitude.

    """
    pass


# === Scores === #

SCORES = {
    'ruler': 5,
    'exalt': 4,
    'dayTrip': 3,
    'nightTrip': 3,
    'partTrip': 3,
    'term': 2,
    'face': 1,
    'fall': -4,
    'exile': -5,
}


def score(ID, sign, lon):
    """ Returns the score of an object on
    a sign and longitude.

    """
    pass


def almutem(sign, lon):
    """ Returns the almutem for a given
    sign and longitude.

    """
    pass


# ----------------------- #
#   EssentialInfo Class   #
# ----------------------- #

class EssentialInfo:
    """ This class represents the Essential dignities
    information for a given object.

    """

    def __init__(self, obj):
        self.obj = obj
        # Include info in instance properties
        info = getInfo(obj.sign, obj.signlon)
        self.__dict__.update(info)
        # Add score and almutem
        self.score = score(obj.id, obj.sign, obj.signlon)
        self.almutem = almutem(obj.sign, obj.signlon)

    def getInfo(self):
        """ Returns the essential dignities for this object. """
        pass

    def getDignities(self):
        """ Returns the dignities belonging to this object. """
        pass

    def isPeregrine(self):
        """ Returns if this object is peregrine. """
        pass
