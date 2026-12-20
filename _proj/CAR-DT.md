---
title: "Unleash the Hidden Power of CAR-Based Model Checking Through Dynamic Traversal"
venue: "TASE 2025"
venue_full: "Theoretical Aspects of Software Engineering"
date: 2025-04-06 12:00:00 +0800 # sorts the list
authors: ["Yibo Dong", "Yu Chen", "Jianwen Li†", "Geguang Pu"] # * equal contribution, † corresponding
summary: "Visits the most promising states first and skips the rest, while keeping the CAR algorithm correct."
links:
  - { name: PDF, url: "/assets/pdf/TASE25.pdf" }
  - { name: DOI, url: "https://doi.org/10.1007/978-3-031-98208-8_22" }
  - { name: Artifact, url: "https://doi.org/10.5281/zenodo.15165732" }
bibtex: |
  @inproceedings{dong2025cardt,
    title = {Unleash the Hidden Power of CAR-Based Model Checking Through Dynamic Traversal},
    author = {Yibo Dong and Yu Chen and Jianwen Li and Geguang Pu},
    booktitle = {Theoretical Aspects of Software Engineering},
    year = {2025}
  }
---

## Abstract

Complementary Approximate Reachability (CAR) is a leading SAT-based model checking algorithm that combines under- and over-approximating state sequences to verify safety properties. However, its performance is hindered by redundant computations caused by the fixed-order traversal of the under-approximating sequence. To address such a limit, in this paper, we propose a dynamic traversal strategy to optimize CAR. By identifying common inefficiency patterns, we introduce heuristic methods and a scoring mechanism to prioritize states that are more likely to advance verification. We also prove that the correctness of the CAR algorithm can be preserved while exploring only a subset of the U-sequence, enabling partial traversal strategies that significantly reduce computational overhead. Experimental results demonstrate that our approach could solve 10% more cases than the previous best CAR implementation and outperform state-of-the-art IC3 model checkers, e.g., IC3-REF. Our method bridges the gap between CAR's theoretical potential and practical scalability, offering a more efficient solution for industrial-scale verification.

![Reordered sequence](/assets/trail/fig/CAR-DT.png)
*The U-sequence after scoring and truncation.*
