# Trained in simulation, tested elsewhere: the experiment

Code for Chmltech Online Journal, Vol. 106, Issue 61. No real robot was used: "the site" is a second, harder simulation.

Needs Python 3.10 or later with numpy, scipy, jax and mujoco (run with MuJoCo 4.2.0 and JAX 0.12.2, on two processor cores and no graphics card). Drawing the pictures needs EGL.

1. `python3 run.py`, started once for each processor core: practice picks, training, tests, practice at the site. About two hours on two cores.
2. `python3 where.py`: where each robot takes hold, and which place would hold best.
3. `python3 limited.py`: the site test with every robot made to grip near the balance point, and slippery parts with a slower lift.
4. `python3 moved.py`: the written rule with its grip moved 12 mm.
5. `python3 practice2.py 0`, then `1` and `2`: the untouched networks on the same scenes, and a gentler way of retraining.
6. `python3 summarize.py` writes `results.json`, which holds every number in the paper.

`pickcell.py` is the cell (scene, picture, grasp); `policy.py` the network and the rule. All random draws are seeded; another processor or version may still give slightly different results. In the download, the folder `out/` holds the outcome of every test pick (0 or 1), so step 6 can be run without the others.

V2, December 23, 2026: a clean pick of a neighboring bracket counts as held; step 3 added; slower lift; tests in each robot's own training scenes.
V1, December 23, 2026: first version.
