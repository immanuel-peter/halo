"""Compare Varloop and the reference tokenizer on the same FineWeb-Edu documents, including attention masks."""

import json
import sys
import tempfile
from pathlib import Path

import yaml

from halo.data.pipeline.coordinated_map import scratch_dataset_maps
from halo.data.preprocessed.metadata import PreprocessingConfig
from halo.data.preprocessed.prepare_dataset_tool import PrepareDatasetArguments, load_input_dataset, load_tokenizer
from halo.data.preprocessed.tokenization import tokenize_dataset
from scripts.benchmarks.reference.canonical import resolve_tokenizer_snapshot
from scripts.benchmarks.reference.preparation import digest_rows, fetch_sample, tokenizer_sha256
from scripts.benchmarks.reference.rows import load_rows, resolve_root, sample_path

VARLOOP = {"id": "thinkingmachines/TML-d24-varloop-research", "revision": "422ff4f8301c1e26ffbc3ec999a16f4bb450e78c"}


def main() -> None:
    row = load_rows()["inkling2-small-tokenization-cpu16"]
    root, _ = resolve_root(None)
    sample = sample_path(root, row)
    record = fetch_sample(sample)
    if record["text_sha256"] != row["dataset"]["text_sha256"]:
        raise ValueError("FineWeb-Edu sample differs from the reference text")
    settings = yaml.safe_load(Path(row["config"]).read_text())
    args = PrepareDatasetArguments(input=str(sample), output=str(root / "unused"))
    dataset = load_input_dataset(args)["train"]
    results = {}
    for model in (row["model"], VARLOOP):
        config = PreprocessingConfig(
            model_name_or_path=resolve_tokenizer_snapshot({"model": model}),
            num_proc=int(row["env"]["HALO_DATASET_NUM_PROC"]),
            **{k: v for k, v in settings.items() if k not in {"input", "output", "model_name_or_path"}},
        )
        tokenizer = load_tokenizer(config)
        with tempfile.TemporaryDirectory(dir=root) as temp, scratch_dataset_maps(str(Path(temp) / "maps")):
            rows = tokenize_dataset(dataset, tokenizer, config)
            digest = digest_rows(rows, ["input_ids", "attention_mask"])
            results[model["id"]] = {
                "revision": model["revision"],
                "tokenizer_sha256": tokenizer_sha256(tokenizer),
                "ids_sha256": digest_rows(rows, ["input_ids"])["content_sha256"],
                "ids_and_masks_sha256": digest["content_sha256"],
                "rows": digest["rows"],
                "tokens": digest["tokens"],
            }
    reference, varloop = results.values()
    if any(reference[key] != varloop[key] for key in reference if key != "revision"):
        raise ValueError(f"Varloop differs from the reference tokenizer: {results}")
    json.dump({"text_sha256": record["text_sha256"], "models": results}, sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
