"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    

    This module provides functions and classes for handling 
    dates and times.
    
    The classes implemented in this file are <Date>, <Time> 
    and <Datetime>. Since time is similar to angles (same 
    string separators and base 60), the <Time> class uses 
    angular functions for internal conversions.

"""

from . import angle

# Calendar types
GREGORIAN = 0
JULIAN = 1


# === Julian Day Number conversions === #

def dateJDN(year, month, day, calendar):
    """ Converts date to Julian Day Number. """
    pass


def jdnDate(jdn):
    """ Converts Julian Day Number to Gregorian date. """
    pass


# ------------------ #
#     Date Class     #
# ------------------ #

class Date:
    """ This class represents a calendar date. It is
    internally represented by a JDN integer.
    
    Objects of this class can be instantiated with 
    dates of type string, list and int (jdn).
    String and date lists are like 'yyyy/mm/dd'.
    
    """

    # Calendar types
    GREGORIAN = GREGORIAN
    JULIAN = JULIAN

    def __init__(self, value, calendar=GREGORIAN):
        if isinstance(value, str):
            # Assume string date such as "2015/03/29"
            value = [int(v) for v in value.split('/')]
            value = dateJDN(value[0], value[1], value[2], calendar)
        elif isinstance(value, list):
            # Assume list date such as [2015,03,29]
            value = dateJDN(value[0], value[1], value[2], calendar)
        self.jdn = int(value)

    def dayofweek(self):
        """ Returns the day of week starting on Sunday as zero. """
        pass

    def date(self):
        """ Returns date as list [yyyy,mm,dd]. """
        pass

    def toList(self):
        """ Returns date as signed list. """
        pass

    def toString(self):
        """ Returns date as string. """
        pass

    def __str__(self):
        return '<%s>' % self.toString()


# ------------------ #
#     Time Class     #
# ------------------ #

class Time:
    """ This class represents a time in the library.
    A time from this class can have negative values.
    
    Objects of this class can be instantiated with
    strings, signed lists or float values.
    String and time lists are like 'hh:mm:ss.'
    
    """

    def __init__(self, value):
        self.value = angle.toFloat(value)

    def getUTC(self, utcoffset):
        """ Returns a new Time object set to UTC given 
        an offset Time object.
        
        """
        pass

    def time(self):
        """ Returns time as list [hh,mm,ss]. """
        pass

    def toList(self):
        """ Returns time as signed list. """
        pass

    def toString(self):
        """ Returns time as string. """
        pass

    def __str__(self):
        return '<%s>' % self.toString()


# ------------------ #
#   Datetime Class   #
# ------------------ #

class Datetime:
    """ This class represents a specific moment in time given by
    a date, a time and an UTC Offset. The UTC Offset is zero
    by default (UTC+0) although an offset can be given.
    
    """

    # Calendar types
    GREGORIAN = GREGORIAN
    JULIAN = JULIAN

    def __init__(self, date, time=0, utcoffset=0, calendar=GREGORIAN):
        # Prepare the variables
        if isinstance(date, Date):
            self.date = date
        else:
            self.date = Date(date, calendar)

        if isinstance(time, Time):
            self.time = time
        else:
            self.time = Time(time)

        if isinstance(utcoffset, Time):
            self.utcoffset = utcoffset
        else:
            self.utcoffset = Time(utcoffset)

        # Compute jd
        self.jd = self.date.jdn + self.time.value / 24.0 - \
                  self.utcoffset.value / 24.0 - 0.5

    @staticmethod
    def fromJD(jd, utcoffset):
        """ Builds a Datetime object given a jd and utc offset. """
        pass

    def getUTC(self):
        """ Returns this Datetime localized for UTC. """
        pass

    def __str__(self):
        return '<%s %s %s>' % (self.date.toString(),
                               self.time.toString(),
                               self.utcoffset.toString())
