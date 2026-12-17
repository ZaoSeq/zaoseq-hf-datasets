# ZaoSeq Hugging Face 資料集

| 資料夾 | HF 資料集 | 來源 |
| --- | --- | --- |
| `price-history/` | `<namespace>/taiwan-gpu-rental-price-history` | https://compute.zaoseq.com/data/gpu-price-history.csv |
| `benchmarks/` | `<namespace>/llm-inference-benchmarks` | GitHub 的 strata-qwen4-bench、basalt-qwen4-bench、qwen4-mtp-bench |

各資料夾的 `README.md` 是 HF 上的說明頁。

## 更新

```
huggingface-cli login
python sync.py --namespace ZaoSeqTech
```

- `--only prices` 或 `--only benchmarks` 只更新其中一個；`--dry-run` 只列出要上傳的檔案。
- GitHub Actions（`.github/workflows/sync.yml`）每週一台北時間 02:00 更新價格資料集；測速資料集在 Actions 頁手動執行，`only` 選 `benchmarks` 或 `all`。權杖放在 repo 的 secret `HF_TOKEN`。
- `daily.csv` 保留每一筆每日資料，不會刪除舊資料，所以可以保存超過網站 90 天範圍的紀錄。
- 價格只含型號、使用方式、時間與價格；不加配置數、庫存或供應來源。
- 新增測速 repo 時，加進 `sync.py` 的 `Benchmarks.studies`，並在 `benchmarks/README.md` 的表格加一列。
- 在本機手動執行時，權杖由 `huggingface-cli login` 存在這台電腦；權杖不放進 repo 的檔案。
