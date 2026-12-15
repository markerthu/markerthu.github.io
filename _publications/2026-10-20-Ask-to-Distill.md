---
title: "Ask to Distill: Learning to Synthesize Data for On-Policy Distillation"
collection: publications
permalink: /publication/2026-10-20-Ask-to-Distill
date: 2026-10-20
venue: '<strong>arXiv</strong> preprint, 2026'
paperurl: 'https://arxiv.org/abs/2610.27450'
citation: 'Jiashuo Sun, Hao Zhang, Xueqiang Xu, Heng Wang, Yixuan Xie, Pengcheng Jiang, Zhenrui Yue, Jiajun Fan, Peiran Li, Ge Liu, Shaowen Wang, Jiawei Han. &quot;Ask to Distill: Learning to Synthesize Data for On-Policy Distillation.&quot; arXiv preprint arXiv:2610.27450, 2026.'
bibtex: |
  @article{DBLP:journals/corr/abs-2610-27450,
    author       = {Jiashuo Sun and
                    Hao Zhang and
                    Xueqiang Xu and
                    Heng Wang and
                    Yixuan Xie and
                    Pengcheng Jiang and
                    Zhenrui Yue and
                    Jiajun Fan and
                    Peiran Li and
                    Ge Liu and
                    Shaowen Wang and
                    Jiawei Han},
    title        = {Ask to Distill: Learning to Synthesize Data for On-Policy Distillation},
    journal      = {CoRR},
    volume       = {abs/2610.27450},
    year         = {2026},
    url          = {https://doi.org/10.48550/arXiv.2610.27450},
    doi          = {10.48550/ARXIV.2610.27450},
    eprinttype   = {arXiv},
    eprint       = {2610.27450},
    timestamp    = {Fri, 20 Nov 2026 12:33:26 +0100},
    biburl       = {https://dblp.org/rec/journals/corr/abs-2610-27450.bib},
    bibsource    = {dblp computer science bibliography, https://dblp.org}
  }
---

Ask-to-Distill learns to write training questions for on-policy distillation without reference answers. A synthesizer initialized from the student is optimized with a distributional surrogate for question value, computed from a frozen student&ndash;teacher pair, and the filtered questions form a prompt-only bank for standard on-policy distillation. Across math, code and agentic tasks it improves on unoptimized student-generated prompts and KL-filtered real questions, and matches or exceeds distillation on a real question bank in the evaluated settings.
