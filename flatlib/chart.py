"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    

    This module implements a class to represent an 
    astrology Chart. It provides methods to handle
    the chart, as well as three relevant properties:
    
    - objects: a list with the chart's objects
    - houses: a list with the chart's houses
    - angles: a list with the chart's angles

    Since houses 1 and 10 may not match the Asc and
    MC in some house systems, the Chart class 
    includes the list of angles. The angles should be
    used when you want to deal with angle's longitudes.
    
    There are also methods to access fixed stars.
    
"""

from . import angle
from . import const
from . import utils
from .ephem import ephem
from .datetime import Datetime


# ------------------ #
#    Chart Class     #
# ------------------ #

class Chart:
    """ This class represents an astrology chart. """

    def __init__(self, date, pos, **kwargs):
        """ Creates an astrology chart for a given
        date and location. 
        
        Optional arguments are:
        - hsys: house system
        - IDs: list of objects to include
        
        """
        # Handle optional arguments
        hsys = kwargs.get('hsys', const.HOUSES_DEFAULT)
        IDs = kwargs.get('IDs', const.LIST_OBJECTS_TRADITIONAL)

        self.date = date
        self.pos = pos
        self.hsys = hsys
        self.objects = ephem.getObjectList(IDs, date, pos)
        self.houses, self.angles = ephem.getHouses(date, pos, hsys)

    def copy(self):
        """ Returns a deep copy of this chart. """
        pass

    # === Properties === #

    def getObject(self, ID):
        """ Returns an object from the chart. """
        pass

    def getHouse(self, ID):
        """ Returns an house from the chart. """
        pass

    def getAngle(self, ID):
        """ Returns an angle from the chart. """
        pass

    def get(self, ID):
        """ Returns an object, house or angle 
        from the chart.
        
        """
        pass

    # === Fixed stars === #

    # The computation of fixed stars is inefficient,
    # so the access must be made directly to the
    # ephemeris only when needed.

    def getFixedStar(self, ID):
        """ Returns a fixed star from the ephemeris. """
        pass

    def getFixedStars(self):
        """ Returns a list with all fixed stars. """
        pass

    # === Houses and angles === #

    def isHouse1Asc(self):
        """ Returns true if House1 is the same as the Asc. """
        pass

    def isHouse10MC(self):
        """ Returns true if House10 is the same as the MC. """
        pass

    # === Other properties === #

    def isDiurnal(self):
        """ Returns true if this chart is diurnal. """
        pass

    def getMoonPhase(self):
        """ Returns the phase of the moon. """
        pass

    # === Solar returns === #

    def solarReturn(self, year):
        """ Returns this chart's solar return for a 
        given year. 
        
        """
        pass
