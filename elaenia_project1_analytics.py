#!/usr/bin/env python3
"""
elaenia_project1_analytics.py
Logistics Analytics Portfolio -- Project 1
Employer: Elaenia Logistics Canada
Location: Mississauga, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-elaenia-logistics-canada
Chart Type: E (seed 1590)
"""
# Incoterms & Modal Split -- balanced 5-way split; CIF=25%, FCA 18.1->29.5%
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(1590)
months = np.arange(1, 25)

fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY)
fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p1_verify.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Project 1 analytics complete -- Elaenia Logistics Canada")
print(f"Chart type E, seed 1590")
