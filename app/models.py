from dataclasses import dataclass
from datetime import datetime

@dataclass
class SystemsMetric:
    timestamp: datetime
    cpu: float
    memory: float
    disk_io: float
    latency: float