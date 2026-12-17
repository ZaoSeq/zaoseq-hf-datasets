---
license: mit
language:
- en
- zh
pretty_name: LLM Inference Benchmarks on Rented GPUs (ZaoSeq Compute)
tags:
- benchmark
- llm-inference
- gpu
- vllm
- speculative-decoding
- traditional-chinese
viewer: false
---

# LLM Inference Benchmarks on Rented GPUs

Raw data, scripts and figures from inference benchmarks run by [ZaoSeq Compute](https://compute.zaoseq.com/en/) on single rented GPUs. Each study measures decode speed with Traditional Chinese, English and Python prompts, concurrency, and memory use, and keeps every run as JSON.

中文：ZaoSeq Compute 在單張租用 GPU 上做的推論實測，原始數據、腳本與圖表。每組測試都分繁體中文、英文、程式碼三種提示，並記錄並發與顯存用量。

| Folder | Study | Hardware | Write-up | Source repo |
| --- | --- | --- | --- | --- |
| `strata-qwen4-35b-a3b/` | Strata 0.2.29 + Qwen4-35B-A3B, Balanced and Ultra packs | RTX 3090 24GB, RTX 4090 24GB, L40S 48GB | [article](https://compute.zaoseq.com/articles/strata-qwen4-35b-a3b/) | [GitHub](https://github.com/ZaoSeq/strata-qwen4-bench) |
| `basalt-qwen4-35b-a3b/` | Basalt 0.7.2 + Qwen4-35B-A3B NVFP4, DFlash 2 / MTP / no drafter | RTX PRO 6000 Blackwell Max-Q 96GB | [article](https://compute.zaoseq.com/articles/basalt-qwen4-35b-a3b/) | [GitHub](https://github.com/ZaoSeq/basalt-qwen4-bench) |
| `vllm-qwen4-mtp/` | vLLM + Qwen/Qwen4-35B-A3B-FP8, MTP k=1..3, concurrency 1–64, context up to 1M tokens | L40S 48GB, RTX PRO 6000 96GB | [article](https://compute.zaoseq.com/articles/qwen4-mtp-l40s-pro6000/) | [GitHub](https://github.com/ZaoSeq/qwen4-mtp-bench) |

Each folder holds:

- `README.md`: results summary, test conditions and how to rerun.
- `data/`: one JSON file per run, plus `env.json` with software versions, launch command, GPU, driver and host description.
- `figures/`: the charts used in the article, generated from `data/`.
- The benchmark scripts (`bench.py` and helpers).

Test conditions (sampling settings, runs per prompt, context length) are listed in each folder's `README.md` and `data/env.json`. Numbers depend on the driver, engine version and host; rerun the scripts before relying on them.

## License

MIT, same as the source repositories. Please credit "ZaoSeq Compute" and link to the article.
