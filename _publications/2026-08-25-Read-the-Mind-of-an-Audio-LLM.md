---
title: "Can We Read the Mind of an Audio LLM? A Verbalizable, Multilingual Middle-Layer Workspace"
collection: publications
permalink: /publication/2026-08-25-Read-the-Mind
date: 2026-08-25
venue: '<strong>arXiv</strong> preprint, 2026'
paperurl: 'https://arxiv.org/abs/2608.24958'
citation: 'Jiajun Fan, Jingyuan Li, Prashanth Gurunath Shivakumar, Qi Luo, Jia-Hong Huang, M. Maruf, Roger Ren, Yile Gu, Rahul Pandey, Ge Liu, Ivan Bulyko. &quot;Can We Read the Mind of an Audio LLM? A Verbalizable, Multilingual Middle-Layer Workspace.&quot; arXiv preprint arXiv:2608.24958, 2026.'
bibtex: |
  @article{DBLP:journals/corr/abs-2608-24958,
    author       = {Jiajun Fan and
                    Jingyuan Li and
                    Prashanth Gurunath Shivakumar and
                    Qi Luo and
                    Jia{-}Hong Huang and
                    M. Maruf and
                    Roger Ren and
                    Yile Gu and
                    Rahul Pandey and
                    Ge Liu and
                    Ivan Bulyko},
    title        = {Can We Read the Mind of an Audio LLM? {A} Verbalizable, Multilingual
                    Middle-Layer Workspace},
    journal      = {CoRR},
    volume       = {abs/2608.24958},
    year         = {2026},
    url          = {https://doi.org/10.48550/arXiv.2608.24958},
    doi          = {10.48550/ARXIV.2608.24958},
    eprinttype   = {arXiv},
    eprint       = {2608.24958},
    timestamp    = {Fri, 11 Sep 2026 14:51:42 +0200},
    biburl       = {https://dblp.org/rec/journals/corr/abs-2608-24958.bib},
    bibsource    = {dblp computer science bibliography, https://dblp.org}
  }
film: "read-the-mind"
projectpage: "/projects/read-the-mind/"
---

An audio LLM is a black box in a specific way: we see what it says, never what it worked out on the way there, and chain-of-thought monitoring only helps if the model writes its reasoning down. Reading a base Qwen3-Omni with a logit lens at the audio-token positions, we find that the answer to a spoken question becomes legible — in words — in the middle layers, before a single token is emitted.
