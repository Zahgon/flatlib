"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    
    
    This module implements functions for retrieving 
    astronomical and astrological data from an ephemeris.
    
    It is as middle layer between the Swiss Ephemeris 
    and user software. Objects are treated as python 
    dicts and jd/lat/lon as float.
  
"""

from . import swe
from . import tools
from flatlib import angle
from flatlib import const


# === Objects === #

def getObject(ID, jd, lat, lon):
    """ Returns an object for a specific date and 
    location.
    
    """
    pass


# === Houses === #

def getHouses(jd, lat, lon, hsys):
    """ Returns lists of houses and angles. """
    pass


# === Fixed stars === #

def getFixedStar(ID, jd):
    """ Returns a fixed star. """
    pass


# === Solar returns === #

def nextSolarReturn(jd, lon):
    """ Return the JD of the next solar return. """
    pass


def prevSolarReturn(jd, lon):
    """ Returns the JD of the previous solar return. """
    pass


# === Sunrise and sunsets === #

def nextSunrise(jd, lat, lon):
    """ Returns the JD of the next sunrise. """
    pass


def nextSunset(jd, lat, lon):
    """ Returns the JD of the next sunset. """
    pass


def lastSunrise(jd, lat, lon):
    """ Returns the JD of the last sunrise. """
    pass


def lastSunset(jd, lat, lon):
    """ Returns the JD of the last sunset. """
    pass


# === Stations === #

def nextStation(ID, jd):
    """ Returns the aproximate jd of the next station. """
    pass


# === Other functions === #

def _signInfo(obj):
    """ Appends the sign id and longitude to an object. """
    pass
