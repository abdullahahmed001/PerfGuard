import csv
from datetime import datetime
from app.models import SystemsMetric

def parse_metics(file_path: str):
    metrics = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                metric = SystemsMetric(
                    timestamp=datetime.fromisoformat(row["timestamp"]),
                    cpu=float(row["cpu"]),
                    memory=float(row["memory"]),
                    disk_io=float(row["disk_io"]),
                    latency=float(row["latency"]),
                )
                metrics.append(metric)

            except Exception as e:
                raise ValueError(f"Failed to parse metric: {row}") from e
    return metrics

