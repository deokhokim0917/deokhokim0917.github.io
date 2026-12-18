# Blender sources

Every building and neighbour in the game is modelled with these scripts (Blender 5 as a Python module: `pip install bpy`).

    python3 home.py ../../models/bld/home.glb
    python3 lab.py ../../models/bld/lab.glb          # also workshop, classroom, office
    python3 chars.py pip ../../models/npc/pip.glb    # also moss, nib

`kit.py` holds the shared parts of the planet's **Seedpod** style: printed regolith shells with ridges, glazed petal caps (one colour per building), copper fittings, arched doors, portholes, leaf-shaped solar panels, lanterns and moss.
Blender's front (−Y) becomes the game's +Z. Animated parts of the neighbours are separate named objects with their origin at the joint (ArmL/ArmR, Neck, LegL0–LegR2, EyeL/EyeR, EarL/EarR).
