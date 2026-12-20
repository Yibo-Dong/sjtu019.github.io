---
title: "Diagnosing Performance Differences in Model Checkers via Runtime-Guided Problem Generation"
venue: "ASE 2025"
venue_full: "40th IEEE/ACM International Conference on Automated Software Engineering"
date: 2025-09-25 12:00:00 +0800 # sorts the list
authors: ["Yibo Dong", "Yicong Xu", "Wenjing Deng", "Yu Chen", "Xiaoyu Zhang", "Jianwen Li", "Chengyu Zhang", "Geguang Pu†"] # * equal contribution, † corresponding
summary: "A feedback-guided generator of small hardware model checking problems that reveal performance differences between checkers."
links:
  - { name: PDF, url: "/assets/pdf/ASE25.pdf" }
  - { name: Artifact, url: "https://zenodo.org/records/16948503" }
  - { name: Video, url: "/assets/video/ASE25_aigrow.mp4" }
  - { name: Poster, url: "/assets/img/ASE_25_Poster.pdf" }
bibtex: |
  @inproceedings{dong2025aigrow,
    title = {Diagnosing Performance Differences in Model Checkers via Runtime-Guided Problem Generation},
    author = {Yibo Dong and Yicong Xu and Wenjing Deng and Yu Chen and Xiaoyu Zhang and Jianwen Li and Chengyu Zhang and Geguang Pu},
    booktitle = {Proceedings of the 40th IEEE/ACM International Conference on Automated Software Engineering},
    year = {2025}
  }
---

## Abstract

Model checking has achieved remarkable success in the hardware domain, largely due to the accumulation of intricate optimizations and finely tuned implementation details. As tools evolve, diagnosing performance differences to better understand the interplay of these factors has become increasingly important. Yet existing problems that reveal such differences are often too large for meaningful inspection, limiting their diagnostic value. To address the problem, this paper proposes AIGROW, a framework for generating hardware model checking problems, and introduces our experience on diagnosing performance differences in model checkers with the generated problems. AIGROW uses a feedback-guided process that evolves problems based on runtime information, selectively retaining those that become more difficult for a target checker. Performance differences are then revealed by evaluating these problems across hardware model checkers that have similar algorithms. Our evaluation demonstrates that AIGROW generates problems that are more than 100 times smaller than those produced by existing generators, while still revealing substantial performance differences. Diagnosing the performance differences has led to concrete improvements in CAR-based checkers: (1) uncovering structural inefficiencies in their exploration strategies, (2) solving 18 previously unsolvable HWMCC’24 problems, and (3) reducing runtime from hours to minutes in several cases.

![Overview of AIGROW](/assets/trail/fig/AIGROW.png)
*Overview of AIGROW.*

## Video

<video controls preload="none" poster="/assets/trail/cover/AIGROW.svg"><source src="/assets/video/ASE25_aigrow.mp4" type="video/mp4"></video>
