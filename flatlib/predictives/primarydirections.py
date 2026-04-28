"""
    This file is part of flatlib - (C) FlatAngle
    Author: JoÃ£o Ventura (flatangleweb@gmail.com)
    

    This module implements the Primary Directions
    method.

    Default assumptions:
    - only directions with the primary motion (direct)
    - only semi-arc method
    - in-zodiaco aspects of promissors to significators
    - in-mundo directions uses latitude of both promissors and significators
    
"""

from flatlib import angle
from flatlib import utils
from flatlib import const
from flatlib.dignities import tables


# === Base functions === #

def arc(pRA, pDecl, sRA, sDecl, mcRA, lat):
    """ Returns the arc of direction between a Promissor 
    and Significator. It uses the generic proportional 
    semi-arc method.
    
    """
    pass


def getArc(prom, sig, mc, pos, zerolat):
    """ Returns the arc of direction between a promissor
    and a significator. Arguments are also the MC, the
    geoposition and zerolat to assume zero ecliptical 
    latitudes.
    
    ZeroLat true => inZodiaco, false => inMundo
    
    """
    pass


# ---------------------------- #
#   Primary Directions Class   #
# ---------------------------- #

class PrimaryDirections:
    """ This class represents the Primary Directions
    for a Chart.
    
    Given the complexity of all possible combinations,
    this class encodes the objects in the following
    functions:
    
    T() - Returns a term
    A() - Returns the antiscia
    C() - Returns the contra antiscia
    D() - Returns the dexter aspect
    S() - Returns the sinister aspect
    N() - Returns the conjunction or opposition aspect
    
    """

    # Define common significators
    SIG_HOUSES = []
    SIG_ANGLES = [const.ASC, const.MC]
    SIG_OBJECTS = [
        const.SUN, const.MOON, const.MERCURY,
        const.VENUS, const.MARS, const.JUPITER,
        const.SATURN, const.PARS_FORTUNA,
        const.NORTH_NODE, const.SOUTH_NODE
    ]

    # Maximum arc
    MAX_ARC = 100

    def __init__(self, chart):
        self.chart = chart
        self.lat = chart.pos.lat
        mc = self.chart.getAngle(const.MC)
        self.mcRA = mc.eqCoords()[0]
        self.terms = self._buildTerms()

    def _buildTerms(self):
        """ Builds a data structure indexing the terms
        longitude by sign and object.
        
        """
        pass

    # === Object creation methods === #

    def G(self, ID, lat, lon):
        """ Creates a generic entry for an object. """
        pass

    def T(self, ID, sign):
        """ Returns the term of an object in a sign. """
        pass

    def A(self, ID):
        """ Returns the Antiscia of an object. """
        pass

    def C(self, ID):
        """ Returns the CAntiscia of an object. """
        pass

    def D(self, ID, asp):
        """ Returns the dexter aspect of an object. """
        pass

    def S(self, ID, asp):
        """ Returns the sinister aspect of an object. """
        pass

    def N(self, ID, asp=0):
        """ Returns the conjunction or opposition aspect 
        of an object. 
        
        """
        pass

    # === Arcs === #

    def _arc(self, prom, sig):
        """ Computes the in-zodiaco and in-mundo arcs 
        between a promissor and a significator.
        
        """
        pass

    def getArc(self, prom, sig):
        """ Returns the arcs between a promissor and
        a significator. Should uses the object creation 
        functions to build the objects.
        
        """
        pass

    # === Lists === #

    def _elements(self, IDs, func, aspList):
        """ Returns the IDs as objects considering the
        aspList and the function.
        
        """
        pass

    def _terms(self):
        """ Returns a list with the objects as terms. """
        pass

    def getList(self, aspList):
        """ Returns a sorted list with all
        primary directions. 
        
        """
        pass


# ------------------ #
#   PD Table Class   #
# ------------------ #

class PDTable:
    """ Represents the Primary Directions table
    for a chart.

    """

    def __init__(self, chart, aspList=const.MAJOR_ASPECTS):
        pd = PrimaryDirections(chart)
        self.table = pd.getList(aspList)

    def view(self, arcmin, arcmax):
        """ Returns the directions within the
        min and max arcs.

        """
        pass

    def bySignificator(self, ID):
        """ Returns all directions to a significator. """
        pass

    def byPromissor(self, ID):
        """ Returns all directions to a promissor. """
        pass
