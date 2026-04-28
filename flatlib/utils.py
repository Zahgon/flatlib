"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    
    This module provides generic utility functions. 
"""

import math
from . import angle


# === Diurnal and nocturnal arcs === #

def ascdiff(decl, lat):
    """ Returns the Ascensional Difference of a point. """
    pass


def dnarcs(decl, lat):
    """ Returns the diurnal and nocturnal arcs of a point. """
    pass


# === Above horizon === #

def isAboveHorizon(ra, decl, mcRA, lat):
    """ Returns if an object's 'ra' and 'decl' 
    is above the horizon at a specific latitude, 
    given the MC's right ascension.
    
    """
    pass


# === Coordinate systems === #

def eqCoords(lon, lat):
    """ Converts from ecliptical to equatorial coordinates. 
    This algorithm is described in book 'Primary Directions', 
    pp. 147-150.
    
    """
    pass
