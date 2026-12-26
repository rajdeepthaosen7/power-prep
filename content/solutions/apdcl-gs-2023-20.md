**Answer: (C) frame.**

### The idea
You send a letter. You put the paper into an envelope, the postman puts the envelope into a bag, the bag goes into a van. At each stage it is packed again and gets another **name**. In a computer network it is the same. The data goes down through layers, and at each layer it is wrapped and called by a new name:

| Layer | Name of the parcel |
|---|---|
| Transport | segment |
| Network | packet |
| **Data link** | **frame** |
| Physical | bits |

### This question
"One packet on any **data link**" → data link layer → **frame**. Option **(C)**.

Why "frame"? This layer puts something at the front (address) **and** at the end (check number). So the data stands between two borders, like a picture in its frame.

### Why not the others
- **(B) block** is the main trap. We speak of blocks of data on a disk or in coding, but not on a network link.
- **(A) group** and **(D) path** are ordinary words. *Path* is the way, not the parcel.

```remember
From top to bottom: **S**egment, **P**acket, **F**rame, **B**its: "**S**ome **P**eople **F**ear **B**irds". Frame ↔ MAC address, packet ↔ IP address.
```

**Asked before (APSC):** APDCL Paper II 2023 Q20.
