from app.models import SystemsMetric
import numpy as np
from typing import List

def average_cpu(metrics: List[SystemsMetric]) -> float:
    if not metrics:
        return 0.0
    return sum(m.cpu for m in metrics) / len(metrics)

def detect_cpu_spikes(metrics: List[SystemsMetric], threshold: float = 85) -> list[SystemsMetric]:
    return [m for m in metrics if m.cpu > threshold]


