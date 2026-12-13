# Submission

<!-- One page at most. This file says in words what submission.yaml says in fields, so keep the two in step:
update this file in the same commit as the manifest, and state no number here that the manifest does not hold. -->

## Track

- Track: opt-inkling
- Model: thinkingmachines/Inkling-2-Small (reference), thinkingmachines/TML-d24-varloop-research (verification)
- Category: tokenization
- Reference row: inkling2-small-tokenization-cpu16 (shared raw-text tokenizer)
- Best-use tracks: none
- Team lead: @immanuel-peter
- Public branch: [work](https://github.com/immanuel-peter/halo/tree/work)

## What changed and why

Halo used to write every raw document to Arrow and then read the IDs and masks back to filter rejected rows. The tokenizer now drops empty documents as it builds each output batch. An explicit schema keeps the columns typed even when a worker rejects its entire shard.

## Result

The kit scored **1.000×**. Across three interleaved repeats per side, the median rose from 6,382,449.7 to 8,010,725.1 tokens/s on the whole FineWeb-Edu sample, the only measured point. The difference fell within the kit's noise margin. Median launch time fell from 30.3 to 26.9 seconds. All reference checks passed.

The separate Varloop check matched the ordered IDs and attention masks from the Inkling tokenizer on both commits. See the [records](artifacts/) and [writeup](https://huggingface.co/spaces/immanuelpeter/halo-varloop-tokenization).

## How to reproduce

```bash
python scripts/benchmarks/reference/compare.py measure inkling2-small-tokenization-cpu16
```

Run inside the Halo 1.3.0 Blackwell image with 16 available CPUs. The RTX 6000 PRO stayed idle. Each clean checkout took 55 seconds with empty caches. Run `python -m competition.verify_varloop` for the additional tokenizer check.

## What it builds on

[Halo](https://github.com/whitecircle/halo), the [Inkling 2 Small](https://huggingface.co/thinkingmachines/Inkling-2-Small) and [Varloop](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) tokenizers from Thinking Machines, and [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu). The manifest pins each revision.

## Limits

The change applies to offline raw text. Chat and vision preprocessing still use the separate filter. This benchmark measures no model forward or training step.

## Acknowledgment

- Rules read and accepted by: @immanuel-peter, 2026-12-13
