"""Identify underutilized VMs across India and USA regions for FinOps right-sizing."""

from __future__ import annotations


def recommend_rightsize(cpu_avg_pct: float, current_sku: str) -> str:
    if cpu_avg_pct < 15.0:
        return f"DOWNSIZE ({current_sku})"
    if cpu_avg_pct > 80.0:
        return f"UPSIZE ({current_sku})"
    return f"OPTIMAL ({current_sku})"


if __name__ == "__main__":
    sample = [("vm-fe-in-01", 9.5, "Standard_D4s_v5"), ("vm-be-us-01", 42.0, "Standard_D4s_v5")]
    for name, cpu, sku in sample:
        print(f"{name}: {recommend_rightsize(cpu, sku)}")
