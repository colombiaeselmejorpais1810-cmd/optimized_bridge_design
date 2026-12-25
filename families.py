# families.py: starting shapes for the search
import math, itertools
import numpy as np
from site88a import JOINTS, joint_ok, FIXED_X, FIXED_Y, DECK_LOAD, AXLES, TRUCK_FACTOR
from catalogue import cost_per_metre, compression_strength, tension_strength, all_stocks
import fast
from legality import member_ok
from moves import snap, dedupe
from search2 import evaluate

