# gpu_eval.py: batch.py on the GPU (runs on your computer, not in the browser)
import math
import numpy as np
import torch
from catalogue import E, DENSITY
from site88a import FIXED_X, FIXED_Y, SITE_COST
import fast
from batch import base_loads

