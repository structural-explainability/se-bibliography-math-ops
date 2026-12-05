# Structural Explainability: Mathematical Operations Bibliography

[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-bibliography-math-ops/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-bibliography-math-ops)
[![Python 3.15](https://img.shields.io/badge/python-3.15%2B-blue?logo=python)](./pyproject.toml)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](./LICENSE)

> A curated bibliography supporting the study, organization,
> exploration, and cross-domain reuse of mathematical
> knowledge and operations.

## Purpose

This repository supports the Structural Explainability
investigation of mathematical operations, their decomposition,
correspondence, composition, and reuse across domains.

The collection brings together historical and contemporary
scholarship to help illuminate the structures, relationships,
and mechanisms underlying mathematical reasoning and discovery.

## Scope

The bibliography includes contributions relevant to:

- Mathematical foundations, abstraction, and reasoning.
- Decomposition, composition, analogy, and cross-domain transfer.
- Mathematical knowledge organization, representation, and reuse.
- Fine-grained scholarly attribution, citation, and provenance.
- Automated mathematical discovery and formal verification.
- Human- and AI-assisted mathematical research.
- Literature exploration and knowledge visualization.

Historical works are included when they help illuminate
mathematical mechanisms, intellectual relationships,
or subsequent developments.

This is a curated research bibliography,
not a comprehensive bibliography of mathematics.

## Bibliography

The [keyword vocabulary](references-keywords.md)
documents the supplied metadata dimensions.

The canonical bibliography is maintained in
[references-curated.bib](references-curated.bib) using BibTeX.

References are organized into sections
and enriched with keywords to support computational
exploration across multiple research areas.

Each publication appears only once in the bibliography,
even when relevant to multiple areas.

Bibliographic identifiers, publication metadata,
and source links are preserved where available.

## Curation

Inclusion is guided by relevance to the Math Ops investigation.

Curator-supplied keywords and annotations support discovery
and exploration and remain distinct from authors'
original contributions.

## Research Context

This project is part of the broader
Structural Explainability research program.

It provides a scholarly foundation for Math Ops,
an investigation of the functional organization
of mathematical knowledge and operations.

The bibliography does not presume a particular taxonomy,
theory, or set of fundamental mathematical operations.

Understanding existing literature always precedes
the development of new research.

## Contributing

Contributions that improve the accuracy, completeness,
or usefulness of the collection are welcome.

Proposed additions should identify the publication
and explain its relevance to the scope of the bibliography.

Proposed changes are subject to editorial review.

See [CONTRIBUTING.md](CONTRIBUTING.md) for instructions
on adding entries to [references-contributed.bib](references-contributed.bib).

## Analysis

Analysis and visualization are provided by
[se-bibliography](https://github.com/structural-explainability/se-bibliography).

```shell
uvx --python 3.15 se-bibliography@latest validate

uvx --python 3.15 se-bibliography@latest build --public-base-url https://structural-explainability.github.io/se-bibliography-math-ops/

uv run python -m zensical serve --open
```

## Status

Active curation.

The draft collection is evolving and is not
a completed literature review.

## Fun Places to Start

- [2019: ⭐Big Math and the One-Brain Barrier A Position Paper and Architecture Proposal](https://arxiv.org/abs/1904.10405)
- [2026: ⭐Recombining earlier mathematics in an AI-assisted proof: The Alpöge-Claude Lean proof of the Riemann hypothesis](https://arxiv.org/abs/2612.00887)

## More

- [1995: ⭐A Model of Analogy-Driven Proof-Plan Construction](https://ijcai.org/proceedings/1995/24)
- [2026: ⭐Knowledge Compression and Reuse in AI and Human Contributions to Mathematics](https://arxiv.org/abs/2612.04372)
- [2026: ⭐Mapping Scholarly Knowledge: A Systematic Review of Knowledge Graphs for Academic Papers (login req)](https://www.sciencedirect.com/science/article/pii/S0306457326002335)

## Citation

See [CITATION.cff](CITATION.cff) for citation information.

Individual scholarly contributions should be attributed
to their original authors.

## License

See [LICENSE](LICENSE) for repository licensing information.

Referenced publications and external resources remain
subject to their respective licenses and terms of use.
