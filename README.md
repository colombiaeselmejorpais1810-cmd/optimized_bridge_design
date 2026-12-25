# my_bridge

My Bridge 88A program, written from scratch.
Downloaded 12/3/2026, 7:13:04 PM.

## Files

- catalogue.py: steel stocks: sizes, strengths, prices
- site88a.py: site 88A: given joints, supports, rules
- loads.py: the 10 load cases
- engine.py: stiffness method: forces and pass/fail
- cost.py: the price of a bridge
- bdc.py: read Bridge Designer files
- sizer.py: choose a stock for every member
- search.py: simulated annealing over shapes
- stats.py: fair experiments: mean, spread, p-value
- bound.py: the proof: a floor on every bridge
- main.py: put it all together
- fast.py: the engine with NumPy: same answers, much faster
- fastsizer.py: cheapest stocks, and the exact best set of stocks
- legality.py: every rule a shape must obey
- moves.py: ten ways to change a shape, and a bandit
- search2.py: cached prices, a learning anneal, polishing
- families.py: starting shapes: 7 families, triangulations, physics
- hunter.py: every core at once, for hours (runs on your computer)
- timelapse.py: a video of the search
- batch.py: thousands of joint positions at once (NumPy, then GPU)
- gpu_eval.py: batch.py on the GPU with PyTorch (your computer only)
- cem.py: the cross-entropy method
- nn.py: optional: a neural network that ranks candidates
- bound2.py: the full proof: every possible member
- finish.py: from the best shape to a .bdc file for Bridge Designer, checked both ways

## Milestones: 17 of 58 pass

- [x] catalogue.py: Sections: area and I
- [x] catalogue.py: Strengths
- [x] catalogue.py: Prices and the full catalogue
- [x] site88a.py: Given joints, supports and site cost
- [x] site88a.py: Where new joints may go
- [x] loads.py: Self-weight
- [x] loads.py: The 10 load cases
- [x] engine.py: The stiffness matrix
- [x] engine.py: Gauss–Jordan with the 0.99 test
- [x] engine.py: Forces in a real bridge
- [x] cost.py: The price
- [x] bdc.py: Read a .bdc file
- [x] sizer.py: The cheapest stock for one member
- [x] sizer.py: Size a whole bridge, then choose the palette
- [x] search.py: Legal shapes and moves
- [x] search.py: A short annealing run
- [ ] stats.py: Mean, spread and a fair test
- [ ] bound.py: Cheapest dollars per kN·m
- [ ] bound.py: A floor from a motion
- [ ] bound.py: The exhaustive check, on a small set of points
- [x] main.py: The whole program
- [ ] fast.py: Stock tables as arrays
- [ ] fast.py: Every stock at every length, at once
- [ ] fast.py: Geometry and loads without loops over members
- [ ] fast.py: The stiffness matrix with np.add.at
- [ ] fast.py: Bridge Designer's Gauss–Jordan, whole rows at once
- [ ] fast.py: analyze: the same answers, fast
- [ ] fast.py: How much faster?
- [ ] fastsizer.py: Which stocks can hold each member
- [ ] fastsizer.py: A good palette, fast (greedy, then improve)
- [ ] fastsizer.py: The exact palette: a mixed-integer program
- [ ] fastsizer.py: Size a whole shape
- [ ] legality.py: Members through the banks or through joints
- [ ] legality.py: valid(): every rule
- [ ] moves.py: Small tools
- [ ] moves.py: The ten moves
- [ ] moves.py: A bandit that learns
- [ ] search2.py: evaluate(), with a cache
- [ ] search2.py: Anneal with a bandit, for a fixed time
- [ ] search2.py: Polish and squeeze
- [ ] families.py: Seven families
- [ ] families.py: Random triangulations
- [ ] families.py: The physics seed: a layout LP
- [ ] hunter.py: Command line and phases
- [ ] hunter.py: The shared archive
- [ ] hunter.py: The log, and frames for the video
- [ ] timelapse.py: Reading the frames back
- [ ] batch.py: Solve many systems at once, no row swaps
- [ ] batch.py: A batch of bridges in one go
- [ ] cem.py: The cross-entropy method
- [ ] nn.py: Forward
- [ ] nn.py: Backward and Adam
- [ ] nn.py: Train it and measure it honestly
- [ ] bound2.py: Every legal place, and a field on a coarse grid
- [ ] bound2.py: The scan: every pair, in blocks
- [ ] bound2.py: The LP for the field, then the proof
- [ ] finish.py: Write a .bdc file
- [ ] finish.py: The summary, and checking a file

## Run it on your computer

Install Python 3 from python.org, open a terminal in this folder and run:

    python main.py

## Part 2: the Hunter

    python -m pip install numpy scipy matplotlib
    python check.py              (from the Home Kit: tests every file, plus what only a real computer can do)
    python hunter.py --hours 0.05 --workers 2      (a 3-minute test)
    python hunter.py --hours 12                    (overnight)
