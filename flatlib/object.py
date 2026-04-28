"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    

    This module implements classes to represent 
    Astrology objects, such as planets, Houses 
    and Fixed-Stars.

"""

from . import const
from . import angle
from . import utils
from . import props


# ------------------ #
#   Generic Object   #
# ------------------ #

class GenericObject:
    """ This class represents a generic object and
    includes properties which are common to all 
    objects on a chart.
    
    """

    def __init__(self):
        self.id = const.NO_PLANET
        self.type = const.OBJ_GENERIC
        self.lon = 0.0
        self.lat = 0.0
        self.sign = const.ARIES
        self.signlon = 0.0

    @classmethod
    def fromDict(cls, _dict):
        """ Builds instance from dictionary of properties. """
        pass

    def copy(self):
        """ Returns a deep copy of this object. """
        pass

    def __str__(self):
        return '<%s %s %s>' % (
            self.id,
            self.sign,
            angle.toString(self.signlon)
        )

    # === Properties === #

    def orb(self):
        """ Returns the orb of this object. """
        pass

    def isPlanet(self):
        """ Returns if this object is a planet. """
        pass

    def eqCoords(self, zerolat=False):
        """ Returns the Equatorial Coordinates of this object. 
        Receives a boolean parameter to consider a zero latitude. 
        
        """
        pass

    # === Functions === #

    def relocate(self, lon):
        """ Relocates this object to a new longitude. """
        pass

    def antiscia(self):
        """ Returns antiscia object. """
        pass

    def cantiscia(self):
        """ Returns contra-antiscia object. """
        pass


# -------------------- #
#   Astrology Object   #
# -------------------- #

class Object(GenericObject):
    """ This class represents an Astrology object, such
    as the sun or the moon, and includes properties and
    functions which are common for all objects.
    
    """

    def __init__(self):
        super().__init__()
        self.type = const.OBJ_PLANET
        self.lonspeed = 0.0
        self.latspeed = 0.0

    def __str__(self):
        string = super().__str__()[:-1]
        return '%s %s>' % (
            string,
            angle.toString(self.lonspeed)
        )

    # === Properties === #

    def orb(self):
        """ Returns the orb of this object. """
        pass

    def meanMotion(self):
        """ Returns the mean daily motion of this object. """
        pass

    def movement(self):
        """ Returns if this object is direct, retrograde 
        or stationary. 
        
        """
        pass

    def gender(self):
        """ Returns the gender of this object. """
        pass

    def faction(self):
        """ Returns the faction of this object. """
        pass

    def element(self):
        """ Returns the element of this object. """
        pass

    # === Functions === #

    def isDirect(self):
        """ Returns if this object is in direct motion. """
        pass

    def isRetrograde(self):
        """ Returns if this object is in retrograde motion. """
        pass

    def isStationary(self):
        """ Returns if this object is stationary. """
        pass

    def isFast(self):
        """ Returns if this object is in fast motion. """
        pass


# ------------------ #
#     House Cusp     #
# ------------------ #

class House(GenericObject):
    """ This class represents a generic house cusp. """

    # The traditional house offset
    _OFFSET = -5.0

    def __init__(self):
        super().__init__()
        self.type = const.OBJ_HOUSE
        self.size = 30.0

    def __str__(self):
        string = super().__str__()[:-1]
        return '%s %s>' % (
            string,
            self.size
        )

    # === Properties === #

    def num(self):
        """ Returns the number of this house [1..12]. """
        pass

    def condition(self):
        """ Returns the condition of this house. 
        The house can be angular, succedent or cadent.
    
        """
        pass

    def gender(self):
        """ Returns the gender of this house. """
        pass

    # === Functions === #

    def isAboveHorizon(self):
        """ Returns true if this house is above horizon. """
        pass

    def inHouse(self, lon):
        """ Returns if a longitude belongs to this house. """
        pass

    def hasObject(self, obj):
        """ Returns true if an object is in this house. """
        pass


# ------------------ #
#     Fixed Star     #
# ------------------ #

class FixedStar(GenericObject):
    """ This class represents a generic fixed star. """

    def __init__(self):
        super().__init__()
        self.type = const.OBJ_FIXED_STAR
        self.mag = 0.0

    def __str__(self):
        string = super().__str__()[:-1]
        return '%s %s>' % (
            string,
            self.mag
        )

    # === Properties === #

    # Map magnitudes to orbs
    _ORBS = [[2, 7.5], [3, 5.5], [4, 3.5], [5, 1.5]]

    def orb(self):
        """ Returns the orb of this fixed star. """
        pass

    # === Functions === #

    def aspects(self, obj):
        """ Returns true if this star aspects another object.
        Fixed stars only aspect by conjunctions. 
        
        """
        pass
