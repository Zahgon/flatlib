"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    
    
    This module implements some utility functions for
    handling the accidental dignities of an Astrology
    Chart.
  
"""

from copy import copy

from flatlib import angle, dignities
from flatlib import const
from flatlib import props
from flatlib import aspects
from flatlib.dignities import essential
from flatlib.tools.chartdynamics import ChartDynamics

# Relations with Sun
COMBUST = 'Combust'
CAZIMI = 'Cazimi'
UNDER_SUN = 'Under the Sun'

# Light
LIGHT_AUGMENTING = 'Augmenting Light'
LIGHT_DIMINISHING = 'Diminishing Light'

# Orientality
ORIENTAL = 'Oriental'
OCCIDENTAL = 'Occidental'

# Haiz
HAIZ = 'Haiz'
CHAIZ = 'Contra-Haiz'


# === Base functions === #

def sunRelation(obj, sun):
    """ Returns an object's relation with the sun. """
    pass


def light(obj, sun):
    """ Returns if an object is augmenting or diminishing light. """
    pass


def orientality(obj, sun):
    """ Returns if an object is oriental or 
    occidental to the sun. 
    
    """
    pass


def viaCombusta(obj):
    """ Returns if an object is in the Via Combusta. """
    pass


def haiz(obj, chart):
    """ Returns if an object is in Haiz. """
    pass


# ---------------------------- #
#   Accidental Dignity Class   #
# ---------------------------- #

# House scores
HOUSE_SCORES = {
    const.HOUSE1: 5,
    const.HOUSE2: 3,
    const.HOUSE3: 1,
    const.HOUSE4: 4,
    const.HOUSE5: 3,
    const.HOUSE6: -3,
    const.HOUSE7: 4,
    const.HOUSE8: -4,
    const.HOUSE9: 2,
    const.HOUSE10: 5,
    const.HOUSE11: 4,
    const.HOUSE12: -5,
}


class AccidentalDignity:
    """ This class provides methods to access the 
    accidental dignities of an object in a Chart.
    
    """

    def __init__(self, obj, chart):
        self.obj = obj
        self.chart = chart
        self.dyn = ChartDynamics(chart)
        self.scoreProperties = None

    # === Houses === #

    def house(self):
        """ Returns the object's house. """
        pass

    def houseScore(self):
        """ Returns the score of the object's house. """
        pass

    # === Relation with Sun === #

    def sunRelation(self):
        """ Returns the relation of the object with the sun. """
        pass

    def isCazimi(self):
        pass

    def isUnderSun(self):
        pass

    def isCombust(self):
        pass

    def light(self):
        """ Returns if object is augmenting or diminishing its 
        light.
        
        """
        pass

    def isAugmentingLight(self):
        pass

    def orientality(self):
        """ Returns the orientality of the object. """
        pass

    def isOriental(self):
        pass

    # === Joys === #

    def inHouseJoy(self):
        """ Returns if the object is in its house of joy. """
        pass

    def inSignJoy(self):
        """ Returns if the object is in its sign of joy. """
        pass

    # === Mutual Receptions === #

    def reMutualReceptions(self):
        """ Returns all mutual receptions with the object
        and other planets, indexed by planet ID. 
        It only includes ruler and exaltation receptions.
        
        """
        pass

    def eqMutualReceptions(self):
        """ Returns a list with mutual receptions with the 
        object and other planets, when the reception is the 
        same for both (both ruler or both exaltation).
        
        It basically return a list with every ruler-ruler and 
        exalt-exalt mutual receptions
        
        """
        pass

    # === Aspects to benefics and malefics === #

    def __aspectLists(self, IDs, aspList):
        """ Returns a list with the aspects that the object
        makes to the objects in IDs. It considers only
        conjunctions and other exact/applicative aspects
        if in aspList.
        
        """
        pass

    def aspectBenefics(self):
        """ Returns a list with the good aspects the object 
        makes to the benefics.
        
        """
        pass

    def aspectMalefics(self):
        """ Returns a list with the bad aspects the object
        makes to the malefics.
        
        """
        pass

    # == Application and Separation from benefics and malefics == #

    def __sepApp(self, IDs, aspList):
        """ Returns true if the object last and next movement are
        separations and applications to objects in list IDs.
        It only considers aspects in aspList.
        
        This function is static since it does not test if the next
        application will be indeed perfected. It considers only
        a snapshot of the chart and not its astronomical movement.
        
        """
        pass

    def isAuxilied(self):
        """ Returns if the object is separating and applying to 
        a benefic considering good aspects.
        
        """
        pass

    def isSurrounded(self):
        """ Returns if the object is separating and applying to 
        a malefic considering bad aspects.
        
        """
        pass

    # === Aspects to Moon Nodes === #

    def isConjNorthNode(self):
        """ Returns if object is conjunct north node. """
        pass

    def isConjSouthNode(self):
        """ Returns if object is conjunct south node. """
        pass

    # === Void of Course, Feral and Haiz === #

    def isVoc(self):
        """ Return if the object is Void of Course. """
        pass

    def isFeral(self):
        """ Returns true if the object does not have any 
        aspects.
        
        """
        pass

    def haiz(self):
        """ Returns the object haiz. """
        pass

    # === Scores === #

    def getScoreProperties(self):
        """ Returns the accidental dignity score of the object 
        as dict. 
        
        """
        pass

    def getActiveProperties(self):
        """ Returns the non-zero accidental dignities. """
        pass

    def score(self):
        """ Returns the sum of the accidental dignities
        score.
        
        """
        pass
