"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    
    
    This module implements functions which are useful
    for flatlib. Basically, it converts internal objects 
    and lists from the ephemeris to flatlib.objects and 
    flatlib.lists.
    
    Flatlib users will want to use this module for 
    accessing the ephemeris.
    
"""

from . import eph
from . import swe

from flatlib.datetime import Datetime
from flatlib.object import (GenericObject, Object,
                            House, FixedStar)
from flatlib.lists import (GenericList, ObjectList,
                           HouseList, FixedStarList)


# === Objects === #

def getObject(ID, date, pos):
    """ Returns an ephemeris object. """
    pass


def getObjectList(IDs, date, pos):
    """ Returns a list of objects. """
    pass


# === Houses and angles === #

def getHouses(date, pos, hsys):
    """ Returns the lists of houses and angles.
    
    Since houses and angles are computed at the
    same time, this function should be fast.
    
    """
    pass


def getHouseList(date, pos, hsys):
    """ Returns a list of houses. """
    pass


def getAngleList(date, pos, hsys):
    """ Returns a list of angles (Asc, MC..) """
    pass


# === Fixed stars === #

def getFixedStar(ID, date):
    """ Returns a fixed star from the ephemeris. """
    pass


def getFixedStarList(IDs, date):
    """ Returns a list of fixed stars. """
    pass


# === Solar returns === #

def nextSolarReturn(date, lon):
    """ Returns the next date when sun is at longitude 'lon'. """
    pass


def prevSolarReturn(date, lon):
    """ Returns the previous date when sun is at longitude 'lon'. """
    pass


# === Sunrise and sunsets === #

def nextSunrise(date, pos):
    """ Returns the date of the next sunrise. """
    pass


def nextSunset(date, pos):
    """ Returns the date of the next sunset. """
    pass


def lastSunrise(date, pos):
    """ Returns the date of the last sunrise. """
    pass


def lastSunset(date, pos):
    """ Returns the date of the last sunset. """
    pass


# === Station === #

def nextStation(ID, date):
    """ Returns the aproximate date of the next station. """
    pass


# === Eclipses === #

def prevSolarEclipse(date):
    """ Returns the Datetime of the maximum phase of the
    previous global solar eclipse.

    """
    pass


def nextSolarEclipse(date):
    """ Returns the Datetime of the maximum phase of the
    next global solar eclipse.

    """
    pass


def prevLunarEclipse(date):
    """ Returns the Datetime of the maximum phase of the
    previous global lunar eclipse.

    """
    pass


def nextLunarEclipse(date):
    """ Returns the Datetime of the maximum phase of the
    next global lunar eclipse.

    """
    pass
