---
title: "Adaptive Divergence Regularized Policy Optimization for Fine-tuning Generative Models"
collection: publications
permalink: /publication/2025-06-01-ADRPO-NeurIPS2025
projectpage: "/projects/adrpo/"
date: 2025-06-01
venue: 'The Thirty-Ninth Annual Conference on Neural Information Processing Systems (<strong>NeurIPS 2025</strong>)'
paperurl: 'https://openreview.net/forum?id=aXO0xg0ttW'
citation: 'Jiajun Fan, Tong Wei, Chaoran Cheng, Yuxin Chen, Ge Liu. &quot;Adaptive Divergence Regularized Policy Optimization for Fine-tuning Generative Models.&quot; NeurIPS 2025.'
bibtex: |
  @inproceedings{DBLP:conf/nips/FanWCCL25,
    author       = {Jiajun Fan and
                    Tong Wei and
                    Chaoran Cheng and
                    Yuxin Chen and
                    Ge Liu},
    editor       = {Danielle Belgrave and
                    Cheng Zhang and
                    Laura N. Montoya and
                    Hsuan{-}Tien Lin and
                    Razvan Pascanu and
                    Piotr Koniusz and
                    Marzyeh Ghassemi and
                    Nancy Chen and
                    Iv{\'{a}}n Vladimir Meza Ru{\'{\i}}z and
                    Arturo Loaiza{-}Bonilla},
    title        = {Adaptive Divergence Regularized Policy Optimization for Fine-tuning
                    Generative Models},
    booktitle    = {Advances in Neural Information Processing Systems 38: Annual Conference
                    on Neural Information Processing Systems 2025, NeurIPS 2025, San Diego,
                    CA, USA, December 2-7, 2025 / Mexico City, Mexico, November 30 - December
                    5, 2025},
    year         = {2025},
    url          = {http://papers.nips.cc/paper\_files/paper/2025/hash/b396d8821d3ac740db8b887b5eda6f18-Abstract-Conference.html},
    timestamp    = {Fri, 10 Jul 2026 07:39:50 +0200},
    biburl       = {https://dblp.org/rec/conf/nips/FanWCCL25.bib},
    bibsource    = {dblp computer science bibliography, https://dblp.org}
  }
film: "adrpo"
---

We propose ADRPO, which dynamically adjusts divergence regularization strength based on advantage estimates — reducing regularization for high-value samples while applying stronger constraints to poor samples. Enables a 2B SD3 model to surpass 4.8B/12B models; also generalizes to LLMs and multimodal reasoning.
