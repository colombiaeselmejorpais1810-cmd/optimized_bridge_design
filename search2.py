# search2.py: price any shape (cached), anneal with a learning move choice, then polish
import math, time, itertools
from legality import valid, key_of, NFIXED
from moves import MOVES, Bandit, neighbor, dedupe
from fastsizer import Problem
import fast

