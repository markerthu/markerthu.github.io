---
title: "Retrieval is Cheap, Show Me the Code: Executable Multi-Hop Reasoning for Retrieval-Augmented Generation"
collection: publications
permalink: /publication/2026-05-13-PyRAG
date: 2026-05-13
venue: '<strong>arXiv</strong> preprint, 2026'
paperurl: 'https://arxiv.org/abs/2605.12975'
citation: 'Jiashuo Sun*, Jimeng Shi*, Yixuan Xie, Saizhuo Wang, Jash Rajesh Parekh, Pengcheng Jiang, Zhiyi Shi, Jiajun Fan, Qinglong Zheng, Peiran Li, Shaowen Wang, Ge Liu, Jiawei Han. &quot;Retrieval is Cheap, Show Me the Code: Executable Multi-Hop Reasoning for Retrieval-Augmented Generation.&quot; arXiv preprint arXiv:2605.12975, 2026.'
bibtex: |
  @article{DBLP:journals/corr/abs-2605-12975,
    author       = {Jiashuo Sun and
                    Jimeng Shi and
                    Yixuan Xie and
                    Saizhuo Wang and
                    Jash Rajesh Parekh and
                    Pengcheng Jiang and
                    Zhiyi Shi and
                    Jiajun Fan and
                    Qinglong Zheng and
                    Peiran Li and
                    Shaowen Wang and
                    Ge Liu and
                    Jiawei Han},
    title        = {Retrieval is Cheap, Show Me the Code: Executable Multi-Hop Reasoning
                    for Retrieval-Augmented Generation},
    journal      = {CoRR},
    volume       = {abs/2605.12975},
    year         = {2026},
    url          = {https://doi.org/10.48550/arXiv.2605.12975},
    doi          = {10.48550/ARXIV.2605.12975},
    eprinttype   = {arXiv},
    eprint       = {2605.12975},
    timestamp    = {Tue, 09 Jun 2026 17:30:39 +0200},
    biburl       = {https://dblp.org/rec/journals/corr/abs-2605-12975.bib},
    bibsource    = {dblp computer science bibliography, https://dblp.org}
  }
---

PyRAG recasts multi-hop retrieval-augmented generation as program synthesis and execution. Rather than a free-form reasoning trace, the model emits an executable Python program over retrieval and QA tools: intermediate states become named variables, the interpreter supplies deterministic feedback instead of ungrounded self-reflection, and the whole chain stays inspectable. That formulation buys compiler-grounded self-repair and execution-driven adaptive retrieval with no extra training. Across PopQA, HotpotQA, 2WikiMultihopQA, MuSiQue and Bamboogle it beats strong baselines in both training-free and RL-trained settings, with the widest margins on compositional multi-hop questions.
