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
- Planned public branch: work

## What changed and why

Halo used to write every raw document to Arrow and then read the IDs and masks back to filter rejected rows. The tokenizer now drops empty documents as it builds each output batch. An explicit schema keeps the columns typed even when a worker rejects its entire shard.

## Result

<!-- The headline number without and with your change, the unit, and the conditions that fix it: GPU type and
count, model, sequence length, batch size, seed, repeats. Then one line per measured point, slowdowns included. -->

## How to reproduce

```bash
python scripts/benchmarks/reference/compare.py measure inkling2-small-tokenization-cpu16
```

<!-- GPUs it needs, the GPU type you measured on, and how many minutes it takes. -->

## What it builds on

[Halo](https://github.com/whitecircle/halo), the [Inkling 2 Small](https://huggingface.co/thinkingmachines/Inkling-2-Small) and [Varloop](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) tokenizers from Thinking Machines, and [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu). The manifest pins each revision.

## Limits

The change applies to offline raw text. Chat and vision preprocessing still use the separate filter. This benchmark measures no model forward or training step.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @immanuel-peter, 2026-12-13
