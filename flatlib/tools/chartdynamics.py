"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    
    
    This module implements the ChartDynamics class for
    handling some of the dynamics of an astrology Chart.
  
"""

from flatlib import const
from flatlib import aspects
from flatlib.dignities import essential


# ----------------------- #
#   ChartDynamics Class   #
# ----------------------- #

class ChartDynamics:

    def __init__(self, chart):
        self.chart = chart

    # === Dignities and Mutual Reception === #

    def inDignities(self, idA, idB):
        """ Returns the dignities of A which belong to B. """
        pass

    def receives(self, idA, idB):
        """ Returns the dignities where A receives B.
        A receives B when (1) B aspects A and (2) B is in 
        dignities of A.

        """
        pass

    def disposits(self, idA, idB):
        """ Returns the dignities where A is dispositor of B. """
        pass

    def mutualReceptions(self, idA, idB):
        """ Returns all pairs of dignities in mutual reception. """
        pass

    def reMutualReceptions(self, idA, idB):
        """ Returns ruler and exaltation mutual receptions. """
        pass

    # === Aspects === #

    def validAspects(self, ID, aspList):
        """ Returns a list with the aspects an object 
        makes with the other six planets, considering a
        list of possible aspects. 
        
        """
        pass

    def aspectsByCat(self, ID, aspList):
        """ Returns the aspects an object makes with the
        other six planets, separated by category (applicative,
        separative, exact). 
        Aspects must be within orb of the object.
        
        """
        pass

    def immediateAspects(self, ID, aspList):
        """ Returns the last separation and next application
        considering a list of possible aspects.

        """
        pass

    def isVOC(self, ID):
        """ Returns if a planet is Void of Course.
        A planet is not VOC if has any exact or applicative aspects
        ignoring the sign status (associate or dissociate).
        
        """
        pass
