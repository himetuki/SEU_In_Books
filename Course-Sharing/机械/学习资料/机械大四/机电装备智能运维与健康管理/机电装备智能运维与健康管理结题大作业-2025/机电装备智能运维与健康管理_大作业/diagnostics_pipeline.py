import argparse
import csv
import json
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from scipy import signal, stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


EPS = 1e-9


def list_bearing_dirs(data_root: Path) -> List[Path]:
    return sorted([p for p in data_root.iterdir() if p.is_dir() and p.name.startswith("Bearing")])


def list_segments(bearing_dir: Path) -> List[Path]:
    return sorted(bearing_dir.glob("acc_*.csv"))


def welch_psd(x: np.ndarray, fs: float) -> Tuple[np.ndarray, np.ndarray]:
    nperseg = min(2048, len(x))
    freqs, psd = signal.welch(x, fs=fs, nperseg=nperseg)
    return freqs, psd


def band_energy(freqs: np.ndarray, psd: np.ndarray, fmin: float, fmax: float) -> float:
    mask = (freqs >= fmin) & (freqs < fmax)
    if not np.any(mask):
        return 0.0
    return float(np.trapezoid(psd[mask], freqs[mask]))


def extract_channel_features(x: np.ndarray, fs: float = 25600.0, prefix: str = "ch1") -> Dict[str, float]:
    feats: Dict[str, float] = {}
    feats[f"{prefix}_mean"] = float(np.mean(x))
    feats[f"{prefix}_std"] = float(np.std(x))
    feats[f"{prefix}_rms"] = float(np.sqrt(np.mean(x ** 2)))
    feats[f"{prefix}_pp"] = float(np.ptp(x))
    feats[f"{prefix}_kurt"] = float(stats.kurtosis(x, fisher=True, bias=False))
    feats[f"{prefix}_skew"] = float(stats.skew(x, bias=False))
    peak = float(np.max(np.abs(x)))
    mean_abs = float(np.mean(np.abs(x))) + EPS
    rms = feats[f"{prefix}_rms"] + EPS
    sqrt_mean = float(np.mean(np.sqrt(np.abs(x)))) + EPS
    feats[f"{prefix}_crest_factor"] = peak / rms
    feats[f"{prefix}_impulse_factor"] = peak / mean_abs
    feats[f"{prefix}_clearance_factor"] = peak / (sqrt_mean ** 2)

    freqs, psd = welch_psd(x, fs)
    psd_sum = float(np.sum(psd) + EPS)
    feats[f"{prefix}_freq_peak"] = float(freqs[int(np.argmax(psd))])
    centroid = float(np.sum(freqs * psd) / psd_sum)
    feats[f"{prefix}_freq_centroid"] = centroid
    feats[f"{prefix}_freq_bandwidth"] = float(np.sqrt(np.sum(((freqs - centroid) ** 2) * psd) / psd_sum))
    feats[f"{prefix}_energy_total"] = float(np.trapezoid(psd, freqs))
    feats[f"{prefix}_energy_0_1k"] = band_energy(freqs, psd, 0, 1000)
    feats[f"{prefix}_energy_1k_3k"] = band_energy(freqs, psd, 1000, 3000)
    feats[f"{prefix}_energy_3k_6k"] = band_energy(freqs, psd, 3000, 6000)

    psd_norm = psd / (psd_sum + EPS)
    feats[f"{prefix}_spec_entropy"] = float(-np.sum(psd_norm * np.log(psd_norm + EPS)))
    return feats


def extract_segment_features(seg_path: Path, fs: float = 25600.0) -> Dict[str, float]:
    arr = np.loadtxt(seg_path, delimiter=",")
    if arr.shape[1] < 6:
        raise ValueError(f"Unexpected column count in {seg_path}")
    ch1 = arr[:, -2].astype(float)
    ch2 = arr[:, -1].astype(float)
    feats = extract_channel_features(ch1, fs=fs, prefix="ch1")
    feats.update(extract_channel_features(ch2, fs=fs, prefix="ch2"))
    return feats


def label_by_scheme(n: int, scheme: str) -> List[str]:
    if n <= 0:
        return []
    if scheme == "binary":
        split = max(1, int(0.4 * n))
        labels = ["normal"] * n
        for i in range(split, n):
            labels[i] = "fault"
        return labels
    if scheme == "stage4":
        b1 = max(1, int(0.2 * n))
        b2 = max(b1 + 1, int(0.5 * n))
        b3 = max(b2 + 1, int(0.8 * n))
        labels = []
        for i in range(n):
            if i < b1:
                labels.append("normal")
            elif i < b2:
                labels.append("early")
            elif i < b3:
                labels.append("mid")
            else:
                labels.append("late")
        return labels
    raise ValueError(f"Unknown label scheme: {scheme}")


def collect_dataset(
    data_root: Path, scheme: str, fs: float = 25600.0
) -> Tuple[np.ndarray, List[str], List[Dict[str, str]], List[str]]:
    feature_rows: List[List[float]] = []
    labels: List[str] = []
    meta: List[Dict[str, str]] = []
    feature_names: List[str] = []
    for bearing_dir in list_bearing_dirs(data_root):
        segments = list_segments(bearing_dir)
        if not segments:
            continue
        seg_labels = label_by_scheme(len(segments), scheme)
        for seg_path, lbl in zip(segments, seg_labels):
            feats = extract_segment_features(seg_path, fs=fs)
            if not feature_names:
                feature_names = list(feats.keys())
            feature_rows.append([feats[k] for k in feature_names])
            labels.append(lbl)
            meta.append({"bearing": bearing_dir.name, "segment": seg_path.name})
    if not feature_rows:
        raise RuntimeError("No data segments found. Check data_root path.")
    feature_array = np.asarray(feature_rows, dtype=float)
    return feature_array, labels, meta, feature_names


def main() -> None:
    parser = argparse.ArgumentParser(description="Bearing fault diagnostics pipeline")
    parser.add_argument("--data-root", type=str, required=True, help="Root folder containing Bearing*/acc_*.csv")
    parser.add_argument("--label-scheme", type=str, default="binary", choices=["binary", "stage4"], help="Labeling strategy")
    parser.add_argument("--test-size", type=float, default=0.2, help="Test split ratio")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--out-dir", type=str, default="outputs", help="Directory to save outputs")
    parser.add_argument("--fs", type=float, default=25600.0, help="Sampling frequency")
    args = parser.parse_args()

    data_root = Path(args.data_root)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Scanning data under {data_root} ...")
    X, labels, meta, feature_names = collect_dataset(data_root, scheme=args.label_scheme, fs=args.fs)
    print(f"Total samples: {len(labels)}, feature dim: {X.shape[1]}")

    y = np.asarray(labels)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=args.test_size, random_state=args.seed, stratify=y if len(set(y)) > 1 else None
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    clf = RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        random_state=args.seed,
        n_jobs=-1,
        class_weight="balanced_subsample",
    )
    clf.fit(X_train_scaled, y_train)
    preds = clf.predict(X_test_scaled)

    acc = accuracy_score(y_test, preds)
    f1 = f1_score(y_test, preds, average="macro")
    print(f"Accuracy: {acc:.4f}, Macro F1: {f1:.4f}")

    report = classification_report(y_test, preds, digits=4)
    print(report)

    labels_sorted = sorted(set(y))
    cm = confusion_matrix(y_test, preds, labels=labels_sorted)
    with open(out_dir / "confusion_matrix.txt", "w", encoding="utf-8") as f:
        f.write("\t" + "\t".join(labels_sorted) + "\n")
        for lbl, row in zip(labels_sorted, cm):
            f.write(lbl + "\t" + "\t".join(str(int(v)) for v in row) + "\n")

    # Save artifacts
    metrics = {
        "accuracy": acc,
        "macro_f1": f1,
        "label_scheme": args.label_scheme,
        "test_size": args.test_size,
        "seed": args.seed,
    }
    with open(out_dir / "metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    with open(out_dir / "classification_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    feature_csv = out_dir / "features_with_labels.csv"
    with open(feature_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        header = ["bearing", "segment"] + feature_names + ["label"]
        writer.writerow(header)
        for meta_row, feats_row, lbl in zip(meta, X, labels):
            writer.writerow([meta_row["bearing"], meta_row["segment"], *feats_row.tolist(), lbl])

    print(f"Artifacts saved to {out_dir}")


if __name__ == "__main__":
    main()
