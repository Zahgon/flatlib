"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    

    This module provides useful functions for handling angles.
    An angle is represented in this library as a <float> value.
  
    It also provides useful functions for handling the conversion 
    of angles between strings, signed lists and float values.
  
    The conversion functions assume that:
    
    1. Angle strings are like "-12:30:00".
    2. Signed lists are like ['-',12,30,00].
    3. Regular lists are like [+12,30,30] or [-0.0,30,30]
    4. Float value are fractions of an angle with base 60.
       Eg. "-12:30:00" is converted to -12.5.
  
    Regular lists are discouraged because it is hard to represent
    negative angles such as ['-',00,30,00]. In this case a -0.0
    should be used, as [-0.0,30,00], and converted to a signed 
    list for further use.
    
"""

import math


# === Angular utilities === #

def norm(angle):
    """ Normalizes an angle between 0 and 360. """
    pass


def znorm(angle):
    """ Normalizes an angle between -180 and 180. """
    pass


def distance(angle1, angle2):
    """ Angular distance from angle1 to angle2 (ccw). """
    pass


def closestdistance(angle1, angle2):
    """ Closest distance from angle1 to angle2 (ccw is positive). """
    pass


# === Signed Lists utilities === #

def _fixSlist(slist):
    """ Guarantees that a signed list has exactly four elements. """
    pass


def _roundSlist(slist):
    """ Rounds a signed list over the last element and removes it. """
    pass


# === Base conversions === #

def strSlist(string):
    """ Converts angle string to signed list. """
    pass


def slistStr(slist):
    """ Converts signed list to angle string. """
    pass


def slistFloat(slist):
    """ Converts signed list to float. """
    pass


def floatSlist(value):
    """ Converts float to signed list. """
    pass


def strFloat(string):
    """ Converts angle string to float. """
    pass


def floatStr(value):
    """ Converts angle float to string. """
    pass


# === Direct conversions === #

def toFloat(value):
    """ Converts string or signed list to float. """
    pass


def toList(value):
    """ Converts angle float to signed list. """
    pass


def toString(value):
    """ Converts angle float to string. """
    pass
