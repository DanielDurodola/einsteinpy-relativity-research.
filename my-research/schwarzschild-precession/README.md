Numerical Investigation of Timelike Geodesics in Schwarzschild Spacetime

Overview

This experiment investigates the motion of a massive test particle in the gravitational field of a non-rotating, spherically symmetric black hole.

The simulation uses the Schwarzschild spacetime solution of Einstein’s field equations and numerically calculates the particle’s timelike geodesic.

Theoretical Background

In General Relativity, freely falling particles follow geodesics in curved spacetime.

The Schwarzschild metric describes the exterior gravitational field of a non-rotating, uncharged spherical mass.

The simulation uses geometrized units:

G = c = M = 1

where G is the gravitational constant, c is the speed of light and M is the central mass.

Computational Method

The experiment uses:

* EinsteinPy for relativistic geodesic integration.
* NumPy for numerical operations.
* Pandas for trajectory data management.
* Matplotlib for orbital visualisation.

The initial position and momentum define a bound-orbit configuration.

Generated Outputs

* schwarzschild_trajectory.csv: Numerical trajectory data.
* schwarzschild_orbit.png: Two-dimensional orbital visualisation.

Scientific Objective

The objective is to examine the orbital trajectory predicted by General Relativity and investigate how curved spacetime affects particle motion.

Limitations

This experiment considers an ideal Schwarzschild spacetime and a test particle.

It does not model the gravitational backreaction of the particle, interactions with other bodies, or a rotating black hole.

Author

Durodola Daniel
Physics Undergraduate | Computational Physics and Scientific Computing
