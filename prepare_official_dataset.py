"""CICIoT2023 preprocessing for Phase 2."""

import argparse
from pathlib import Path
import hashlib
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent

RAW = ROOT / "data/public/ciciot2023/official_csv"

DEFAULT_OUTPUT = ROOT / (
    "data/public/ciciot2023/processed/"
    "official_features_clean.csv"
)

FILES = {
    "BenignTraffic.pcap.csv": (0, "benign"),
    "BenignTraffic1.pcap.csv": (0, "benign"),
    "BenignTraffic2.pcap.csv": (0, "benign"),
    "BenignTraffic3.pcap.csv": (0, "benign"),
    "Recon-OSScan.pcap.csv": (1, "os_scan"),
    "Recon-PortScan.pcap.csv": (1, "port_scan")
}

EXPECTED_ROWS = {
    "BenignTraffic.pcap.csv": 362342,
    "BenignTraffic1.pcap.csv": 295565,
    "BenignTraffic2.pcap.csv": 310395,
    "BenignTraffic3.pcap.csv": 129824,
    "Recon-OSScan.pcap.csv": 98255,
    "Recon-PortScan.pcap.csv": 82283
}

def sha256(path):
    digest = hashlib.sha256()

    with path.open("rb") as f:
        for chunk in iter(
            lambda: f.read(1024 * 1024), b""
        ):
            digest.update(chunk)

    return digest.hexdigest()

def prepare():

    frames = []
    reference_columns = None
    total_raw = 0
    total_removed = 0

    for filename, (label, scenario) in FILES.items():

        path = RAW / filename

        if not path.is_file():
            raise FileNotFoundError(path)

        df = pd.read_csv(path, low_memory=False)

        columns = df.columns.tolist()

        assert len(columns) == 39

        if reference_columns is None:
            reference_columns = columns
        else:
            assert columns == reference_columns

        before = len(df)
        total_raw += before

        df = df.apply(
            pd.to_numeric, errors="coerce"
        )

        df = df.replace(
            [np.inf, -np.inf], np.nan
        )

        df = df.dropna().copy()

        removed = before - len(df)
        total_removed += removed

        assert len(df) == EXPECTED_ROWS[filename]

        df["label"] = label
        df["scenario"] = scenario
        df["source_file"] = filename

        frames.append(df)

        print("\\nFile:", filename)
        print("SHA256:", sha256(path))
        print("Raw rows:", before)
        print("Clean rows:", len(df))
        print("Removed rows:", removed)

    result = pd.concat(
        frames, ignore_index=True
    )

    assert result.shape == (1278664, 42)
    assert result.isna().sum().sum() == 0
    assert total_removed == 70

    assert result["label"].value_counts().to_dict() == {
        0: 1098126,
        1: 180538
    }

    print("\\n=== PREPROCESSING SUMMARY ===")
    print("Raw rows:", total_raw)
    print("Removed rows:", total_removed)
    print("Clean rows:", len(result))
    print("Features:", len(reference_columns))
    print("Total columns:", len(result.columns))
    print("Missing values:", result.isna().sum().sum())
    print(result["label"].value_counts())

    return result

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT
    )

    parser.add_argument(
        "--verify-only",
        action="store_true"
    )

    args = parser.parse_args()

    result = prepare()

    if args.verify_only:

        existing = pd.read_csv(
            DEFAULT_OUTPUT,
            low_memory=False
        )

        pd.testing.assert_frame_equal(
            result,
            existing,
            check_dtype=False,
            check_exact=False,
            rtol=1e-12,
            atol=1e-12
        )

        print("\\nExisting dataset verification: PASS")

    else:

        args.output.parent.mkdir(
            parents=True, exist_ok=True
        )

        with args.output.open(
            "x", encoding="utf-8", newline=""
        ) as f:
            result.to_csv(f, index=False)

        print("Saved:", args.output)

    print("OFFICIAL_DATASET_PREPARATION_SUCCESSFUL")

if __name__ == "__main__":
    main()
