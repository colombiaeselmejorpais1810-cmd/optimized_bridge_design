# bound2.py: the full proof
import math, time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from site88a import JOINTS, joint_ok, FIXED_X, FIXED_Y, DECK_LOAD, AXLES, TRUCK_FACTOR, SITE_COST
import fast

