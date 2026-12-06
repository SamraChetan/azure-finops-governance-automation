# Azure FinOps & Governance Automation

[![PowerShell](https://img.shields.io/badge/PowerShell-Automation-5391FE?style=for-the-badge&logo=powershell&logoColor=white)](https://learn.microsoft.com/powershell/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

Production-ready **FinOps cost optimization**, **Azure Policy guardrails**, and **Bastion / Key Vault security auditing** runbooks for multi-region Azure workloads.

## Automation Flow

```mermaid
flowchart LR
    AP["Azure Policy Guardrails"] --> Audit["Scheduled FinOps & Security Audits"]
    Audit --> PIP["Unused Public IP Cleanup"]
    Audit --> VM["VM Right-Sizing Report"]
    Audit --> Sec["Bastion & Key Vault Audit"]
```

## Repository Structure

```text
azure-finops-governance-automation/
├── policies/
│   └── require-nsg-and-tags.json
├── scripts/
│   ├── audit-unused-public-ips.ps1
│   ├── rightsize-vm-report.py
│   └── bastion-session-audit.ps1
├── .gitignore
├── LICENSE
└── README.md
```
