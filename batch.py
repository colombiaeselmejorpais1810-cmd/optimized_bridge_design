# batch.py: price many joint positions of one shape at once
import math
import numpy as np
from catalogue import E, DENSITY
from site88a import FIXED_X, FIXED_Y, DECK_LOAD, AXLES, TRUCK_FACTOR, SITE_COST
from fast import S_A, S_I, S_FY, S_T, S_CPM

