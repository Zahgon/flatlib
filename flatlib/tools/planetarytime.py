"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    
    
    This module provides useful functions for handling 
    planetary times.
    
    The most import element is the HourTable class 
    which handles all queries to the planetary rulers 
    and hour rulers, including the start and ending 
    datetimes of each hour ruler.
  
"""

from flatlib import const
from flatlib.ephem import ephem
from flatlib.datetime import Datetime

# Planetary rulers starting at Sunday
DAY_RULERS = [
    const.SUN,
    const.MOON,
    const.MARS,
    const.MERCURY,
    const.JUPITER,
    const.VENUS,
    const.SATURN
]

NIGHT_RULERS = [
    const.JUPITER,
    const.VENUS,
    const.SATURN,
    const.SUN,
    const.MOON,
    const.MARS,
    const.MERCURY
]

# Planetary hours round list starting 
# at Sunday's sunrise
ROUND_LIST = [
    const.SUN,
    const.VENUS,
    const.MERCURY,
    const.MOON,
    const.SATURN,
    const.JUPITER,
    const.MARS
]


# === Private functions === #

def nthRuler(n, dow):
    """ Returns the n-th hour ruler since last sunrise
    by day of week. Both arguments are zero based.
    
    """
    pass


def hourTable(date, pos):
    """ Creates the planetary hour table for a date 
    and position. 
    
    The table includes both diurnal and nocturnal 
    hour sequences and each of the 24 entries (12 * 2)
    are like (startJD, endJD, ruler).
    
    """
    pass


def getHourTable(date, pos):
    """ Returns an HourTable object. """
    pass


# ------------------- #
#   HourTable Class   #
# ------------------- #

class HourTable:
    """ This class represents a Planetary Hour Table
    and includes methods to access its properties.
    
    """

    def __init__(self, table, date):
        self.table = table
        self.date = date
        self.currIndex = self.index(date)

    def index(self, date):
        """ Returns the index of a date in the table. """
        pass

    # === Properties === #

    def dayRuler(self):
        """ Returns the current day ruler. """
        pass

    def nightRuler(self):
        """ Returns the current night ruler. """
        pass

    def currRuler(self):
        """ Returns the current day or night 
        ruler considering if it's day or night.
        
        """
        pass

    def hourRuler(self):
        """ Returns the current hour ruler. """
        pass

    def currInfo(self):
        """ Returns information about the current
        planetary time.
        
        """
        pass

    def indexInfo(self, index):
        """ Returns information about a specific 
        planetary time. 
        
        """
        pass
