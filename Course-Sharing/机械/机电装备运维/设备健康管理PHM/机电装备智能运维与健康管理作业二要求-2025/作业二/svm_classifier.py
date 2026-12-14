import json
import os
from collections import Counter
from typing import Dict, Tuple

import numpy as np
import svgwrite
import xlrd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


def load_dataset(path: str) -> Tuple[np.ndarray, np.ndarray]:
    book = xlrd.open_workbook(path)
    sheet = book.sheet_by_index(0)
    records = []
    for row_idx in range(sheet.nrows):
        row = sheet.row_values(row_idx)
        if len(row) < 3:
            continue
        label = row[2]
        # Skip header row that contains the Chinese column names.
        if isinstance(label, str):
            continue
        x1, x2 = float(row[0]), float(row[1])
        records.append((x1, x2, int(label)))
    if not records:
        raise ValueError("No valid rows found in dataset.")
    X = np.array([[r[0], r[1]] for r in records], dtype=float)
    y = np.array([r[2] for r in records], dtype=int)
    return X, y


def stratified_split(
    X: np.ndarray,
    y: np.ndarray,
    train_ratio: float = 0.8,
    seed: int = 42,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    labels = np.unique(y)
    train_indices, test_indices = [], []
    for label in labels:
        idx = np.where(y == label)[0]
        rng.shuffle(idx)
        split = int(len(idx) * train_ratio)
        train_indices.append(idx[:split])
        test_indices.append(idx[split:])
    train_idx = np.concatenate(train_indices)
    test_idx = np.concatenate(test_indices)
    return X[train_idx], X[test_idx], y[train_idx], y[test_idx]


def train_and_evaluate(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
) -> Tuple[Dict, Pipeline]:
    pipeline = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("svc", SVC(kernel="rbf", gamma="scale", C=2.0)),
        ]
    )
    pipeline.fit(X_train, y_train)
    train_pred = pipeline.predict(X_train)
    test_pred = pipeline.predict(X_test)

    labels = sorted(np.unique(np.concatenate([y_train, y_test])))
    metrics = {
        "train_size": int(len(y_train)),
        "test_size": int(len(y_test)),
        "class_counts": {int(k): int(v) for k, v in Counter(y_train).items()},
        "train_accuracy": float(accuracy_score(y_train, train_pred)),
        "test_accuracy": float(accuracy_score(y_test, test_pred)),
        "classification_report": classification_report(
            y_test, test_pred, labels=labels, output_dict=True
        ),
        "confusion_matrix": confusion_matrix(y_test, test_pred, labels=labels).tolist(),
    }
    return metrics, pipeline


def save_metrics(metrics: Dict, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, ensure_ascii=False, indent=2)


def print_summary(metrics: Dict) -> None:
    print("Train size:", metrics["train_size"])
    print("Test size:", metrics["test_size"])
    print("Class counts (train):", metrics["class_counts"])
    print("Train accuracy: {:.4f}".format(metrics["train_accuracy"]))
    print("Test accuracy: {:.4f}".format(metrics["test_accuracy"]))
    print("Classification report (test):")
    for label, stats in metrics["classification_report"].items():
        if label in {"accuracy", "macro avg", "weighted avg"}:
            continue
        print(
            f"  Class {label}: precision={stats['precision']:.4f}, "
            f"recall={stats['recall']:.4f}, f1={stats['f1-score']:.4f}, support={stats['support']}"
        )
    print("Confusion matrix (rows=true, cols=pred):")
    for row in metrics["confusion_matrix"]:
        print("  ", row)


def _make_canvas(bounds: Tuple[float, float, float, float], width: int = 800, height: int = 600):
    x_min, x_max, y_min, y_max = bounds
    dx, dy = x_max - x_min, y_max - y_min
    # Protect against zero range.
    dx = dx if dx > 1e-9 else 1.0
    dy = dy if dy > 1e-9 else 1.0

    def to_canvas(x: float, y: float) -> Tuple[float, float]:
        px = (x - x_min) / dx * width
        py = height - (y - y_min) / dy * height
        return px, py

    return svgwrite.Drawing(size=(f"{width}px", f"{height}px")), to_canvas, width, height


def plot_dataset(X: np.ndarray, y: np.ndarray, path: str) -> None:
    labels = sorted(np.unique(y))
    colors = {lbl: col for lbl, col in zip(labels, ["#1f77b4", "#d62728", "#2ca02c", "#ff7f0e"])}
    padding = 0.2
    bounds = (
        X[:, 0].min() - padding,
        X[:, 0].max() + padding,
        X[:, 1].min() - padding,
        X[:, 1].max() + padding,
    )
    dwg, to_canvas, _, _ = _make_canvas(bounds)
    for xi, yi, lbl in zip(X[:, 0], X[:, 1], y):
        cx, cy = to_canvas(xi, yi)
        dwg.add(dwg.circle(center=(cx, cy), r=4, fill=colors[lbl], opacity=0.8))
    dwg.add(dwg.text("全量数据分布", insert=(10, 20), fill="#333", font_size="16px"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    dwg.saveas(path)


def plot_split(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
    path: str,
) -> None:
    labels = sorted(np.unique(np.concatenate([y_train, y_test])))
    colors = {lbl: col for lbl, col in zip(labels, ["#1f77b4", "#d62728", "#2ca02c", "#ff7f0e"])}
    padding = 0.2
    X_all = np.vstack([X_train, X_test])
    bounds = (
        X_all[:, 0].min() - padding,
        X_all[:, 0].max() + padding,
        X_all[:, 1].min() - padding,
        X_all[:, 1].max() + padding,
    )
    dwg, to_canvas, _, _ = _make_canvas(bounds)
    for xi, yi, lbl in zip(X_train[:, 0], X_train[:, 1], y_train):
        cx, cy = to_canvas(xi, yi)
        dwg.add(dwg.circle(center=(cx, cy), r=4, fill=colors[lbl], opacity=0.8))
    for xi, yi, lbl in zip(X_test[:, 0], X_test[:, 1], y_test):
        cx, cy = to_canvas(xi, yi)
        dwg.add(
            dwg.rect(
                insert=(cx - 4, cy - 4),
                size=(8, 8),
                fill="none",
                stroke=colors[lbl],
                stroke_width=1.6,
                opacity=0.9,
            )
        )
    dwg.add(dwg.text("训练(圆) / 测试(方) 划分", insert=(10, 20), fill="#333", font_size="16px"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    dwg.saveas(path)


def plot_decision_boundary(
    pipeline: Pipeline,
    X: np.ndarray,
    y: np.ndarray,
    path: str,
    grid_steps: int = 200,
) -> None:
    labels = sorted(np.unique(y))
    colors = {lbl: col for lbl, col in zip(labels, ["#1f77b4", "#d62728", "#2ca02c", "#ff7f0e"])}
    padding = 0.3
    bounds = (
        X[:, 0].min() - padding,
        X[:, 0].max() + padding,
        X[:, 1].min() - padding,
        X[:, 1].max() + padding,
    )
    x_min, x_max, y_min, y_max = bounds
    xx, yy = np.meshgrid(
        np.linspace(x_min, x_max, grid_steps),
        np.linspace(y_min, y_max, grid_steps),
    )
    grid = np.c_[xx.ravel(), yy.ravel()]
    preds = pipeline.predict(grid).reshape(xx.shape)

    dwg, to_canvas, w_px, h_px = _make_canvas(bounds)
    cell_w = w_px / grid_steps
    cell_h = h_px / grid_steps
    # Draw coarse background cells for decision regions.
    for i in range(grid_steps):
        for j in range(grid_steps):
            lbl = preds[i, j]
            x0, y0 = to_canvas(xx[i, j], yy[i, j])
            dwg.add(
                dwg.rect(
                    insert=(x0, y0 - cell_h),
                    size=(cell_w, cell_h),
                    fill=colors[lbl],
                    opacity=0.08,
                    stroke="none",
                )
            )

    for xi, yi, lbl in zip(X[:, 0], X[:, 1], y):
        cx, cy = to_canvas(xi, yi)
        dwg.add(dwg.circle(center=(cx, cy), r=4, fill=colors[lbl], stroke="#222", stroke_width=0.5, opacity=0.9))

    dwg.add(dwg.text("决策边界与样本分布", insert=(10, 20), fill="#333", font_size="16px"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    dwg.saveas(path)


def plot_confusion(confusion: np.ndarray, labels: np.ndarray, path: str) -> None:
    n = confusion.shape[0]
    dwg = svgwrite.Drawing(size=(f"{80 + 80 * n}px", f"{80 + 80 * n}px"))
    max_val = confusion.max() if confusion.size else 1
    cell = 60
    for i in range(n):
        for j in range(n):
            val = confusion[i, j]
            intensity = 0 if max_val == 0 else int(255 - 180 * (val / max_val))
            color = f"rgb(30,{intensity},{intensity})"
            x = 60 + j * cell
            y = 60 + i * cell
            dwg.add(dwg.rect(insert=(x, y), size=(cell, cell), fill=color, stroke="#222", stroke_width=1))
            dwg.add(dwg.text(str(val), insert=(x + cell / 2 - 8, y + cell / 2 + 5), fill="#fff", font_size="14px"))
    for idx, lbl in enumerate(labels):
        dwg.add(dwg.text(f"Pred {lbl}", insert=(60 + idx * cell + 5, 50), fill="#333", font_size="12px"))
        dwg.add(dwg.text(f"True {lbl}", insert=(5, 60 + idx * cell + 20), fill="#333", font_size="12px"))
    dwg.add(dwg.text("混淆矩阵", insert=(10, 20), fill="#333", font_size="16px"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    dwg.saveas(path)


def main() -> None:
    X, y = load_dataset("pca_data_analysis.xls")
    X_train, X_test, y_train, y_test = stratified_split(X, y, train_ratio=0.8, seed=42)
    metrics, pipeline = train_and_evaluate(X_train, y_train, X_test, y_test)
    save_metrics(metrics, os.path.join("artifacts", "results.json"))
    print_summary(metrics)

    # 绘制图像占位：数据分布、训练/测试划分、决策边界、混淆矩阵。
    plot_dataset(X, y, os.path.join("artifacts", "dataset_scatter.svg"))
    plot_split(X_train, y_train, X_test, y_test, os.path.join("artifacts", "split_scatter.svg"))
    plot_decision_boundary(pipeline, X, y, os.path.join("artifacts", "decision_boundary.svg"))
    plot_confusion(
        np.array(metrics["confusion_matrix"]),
        np.array(sorted(np.unique(y))),
        os.path.join("artifacts", "confusion_matrix.svg"),
    )


if __name__ == "__main__":
    main()
