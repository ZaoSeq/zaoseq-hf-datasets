import argparse
import csv
import io
import shutil
import subprocess
import tempfile
import urllib.request
from abc import ABC, abstractmethod
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download
from huggingface_hub.utils import RepositoryNotFoundError

ROOT = Path(__file__).resolve().parent


class Dataset(ABC):
    """One Hugging Face dataset repo built from a local card folder."""

    card_dir: Path
    repo_name: str

    def __init__(self, api: HfApi, namespace: str):
        self.api = api
        self.repo_id = f"{namespace}/{self.repo_name}"

    @abstractmethod
    def build(self, out: Path) -> None: ...

    def publish(self, dry_run: bool) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            shutil.copy(self.card_dir / "README.md", out / "README.md")
            self.build(out)
            files = sorted(str(p.relative_to(out)) for p in out.rglob("*") if p.is_file())
            print(f"{self.repo_id}: {len(files)} files")
            if dry_run:
                for f in files:
                    print("  ", f)
                return
            if not self.api.repo_exists(self.repo_id, repo_type="dataset"):
                self.api.create_repo(self.repo_id, repo_type="dataset")
            self.api.upload_folder(repo_id=self.repo_id, repo_type="dataset", folder_path=out, commit_message="Update data")


class PriceHistory(Dataset):
    """Keeps every daily row ever published; latest.csv mirrors the website file."""

    card_dir = ROOT / "price-history"
    repo_name = "taiwan-gpu-rental-price-history"
    source = "https://compute.zaoseq.com/data/gpu-price-history.csv"
    key = ("model", "mode", "start_utc")

    def build(self, out: Path) -> None:
        req = urllib.request.Request(self.source, headers={"User-Agent": "zaoseq-hf-sync/1.0"})
        latest = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
        rows = list(csv.DictReader(io.StringIO(latest)))
        header = list(rows[0].keys())
        daily = {tuple(r[k] for k in self.key): r for r in self._existing_daily()}
        for r in rows:
            if r["granularity"] == "day":
                daily[tuple(r[k] for k in self.key)] = r
        (out / "latest.csv").write_text(latest, encoding="utf-8", newline="")
        with (out / "daily.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header)
            w.writeheader()
            w.writerows(sorted(daily.values(), key=lambda r: (r["start_utc"], r["model"], r["mode"])))

    def _existing_daily(self) -> list[dict]:
        try:
            if not self.api.file_exists(self.repo_id, "daily.csv", repo_type="dataset"):
                return []
        except RepositoryNotFoundError:
            return []
        path = hf_hub_download(self.repo_id, "daily.csv", repo_type="dataset", force_download=True)
        with open(path, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))


class Benchmarks(Dataset):
    """Copies data, figures, scripts and README of each public benchmark repo."""

    card_dir = ROOT / "benchmarks"
    repo_name = "llm-inference-benchmarks"
    studies = {
        "strata-qwen4-35b-a3b": "ZaoSeq/strata-qwen4-bench",
        "basalt-qwen4-35b-a3b": "ZaoSeq/basalt-qwen4-bench",
        "vllm-qwen4-mtp": "ZaoSeq/qwen4-mtp-bench",
    }
    skip = {".git", ".gitattributes", "LICENSE"}

    def build(self, out: Path) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for folder, repo in self.studies.items():
                src = Path(tmp) / folder
                subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{repo}.git", str(src)], check=True)
                shutil.copytree(src, out / folder, ignore=lambda _d, names: [n for n in names if n in self.skip])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--namespace", required=True, help="Hugging Face user or organization")
    parser.add_argument("--only", choices=["prices", "benchmarks"])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    api = HfApi()
    datasets = {"prices": PriceHistory, "benchmarks": Benchmarks}
    for name, cls in datasets.items():
        if args.only in (None, name):
            cls(api, args.namespace).publish(args.dry_run)


if __name__ == "__main__":
    main()
