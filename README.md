# ⚙️ toil-tracker

[![CI](https://github.com/SanjaySundarMurthy/toil-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/SanjaySundarMurthy/toil-tracker/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/toil-tracker)](https://pypi.org/project/toil-tracker/)
[![PyPI](https://img.shields.io/pypi/v/toil-tracker)](https://pypi.org/project/toil-tracker/)

**SRE toil measurement and automation opportunity identifier.**

Analyzes operational toil against 10 rules (TOIL-001 to TOIL-010) covering manual tasks, automation ROI, incident response, deployment automation, access management, scaling, and toil budgets.

## Installation

```bash
pip install toil-tracker
```

## Usage

```bash
# Analyze toil inventory
toil-tracker analyze toil-inventory.yaml

# Fail on critical findings
toil-tracker analyze toil-inventory.yaml --fail-on critical

# JSON output
toil-tracker analyze toil-inventory.yaml --format json

# Custom team capacity
toil-tracker analyze toil-inventory.yaml --capacity 4160

# Run demo
toil-tracker demo

# List rules
toil-tracker rules
```

## Rules

| Rule | Severity | Title |
|------|----------|-------|
| TOIL-001 | CRITICAL | High-Frequency Manual Task |
| TOIL-002 | HIGH | High Annual Time Investment |
| TOIL-003 | HIGH | Quick Automation ROI |
| TOIL-004 | MEDIUM | Multi-Person Toil |
| TOIL-005 | HIGH | Incident-Related Toil |
| TOIL-006 | MEDIUM | Deployment Toil |
| TOIL-007 | MEDIUM | Access Management Toil |
| TOIL-008 | HIGH | Scaling Toil |
| TOIL-009 | LOW | Low Automation Potential Task |
| TOIL-010 | CRITICAL | Toil Budget Exceeded |


## Command Reference

### `toil-tracker analyze`

Analyze toil inventory for automation opportunities.

```bash
toil-tracker analyze <inventory-file> [OPTIONS]

Options:
  --format [text|json]    Output format (default: text)
  --fail-on [SEVERITY]    Exit with code 1 if findings at this level
  --output FILE           Write report to file
  --capacity HOURS        Annual team capacity in hours (default: 2080)
```

### `toil-tracker demo`

Run built-in demo with sample toil inventory.

```bash
toil-tracker demo
```

### `toil-tracker rules`

Display all 10 toil analysis rules.

```bash
toil-tracker rules
```

## Sample Output

```
toil-tracker v1.0.0 - SRE Toil Analyzer

Analyzing: toil-inventory.yaml
Tasks found: 12 | Team capacity: 2080 hrs/year

  TOIL-001 [CRITICAL] High-Frequency Manual Task
    â†’ "SSL Certificate Renewal" runs 52x/year, 2hrs each = 104 hrs/year
  TOIL-003 [HIGH] Quick Automation ROI
    â†’ "Log Rotation" can be automated, saving 78 hrs/year (ROI: 3 months)
  TOIL-010 [CRITICAL] Toil Budget Exceeded
    â†’ Team toil: 45% of capacity (target: <30%)

Summary:
  Total annual toil: 936 hrs (45% of capacity)
  Automatable toil: 624 hrs (67% of total)
  Estimated savings: $62,400/year
  Top automation target: SSL Certificate Renewal (104 hrs/year)

Score: 35/100 (Grade: F)
```

## Inventory File Format

```yaml
toil_tasks:
  - name: SSL Certificate Renewal
    frequency: weekly
    duration_hours: 2
    manual: true
    automatable: true
    team_members: 2
    category: security
  - name: Log Rotation
    frequency: daily
    duration_hours: 0.5
    manual: true
    automatable: true
    category: operations
```

## License

MIT

---

## Author

**Sanjay S** — [GitHub](https://github.com/SanjaySundarMurthy)


## 🐳 Docker

Run without installing Python:

```bash
# Build the image
docker build -t toil-tracker .

# Run
docker run --rm toil-tracker --help

# Example with volume mount
docker run --rm -v ${PWD}:/workspace toil-tracker [command] /workspace
```

Or pull from the container registry:

```bash
docker pull ghcr.io/SanjaySundarMurthy/toil-tracker:latest
docker run --rm ghcr.io/SanjaySundarMurthy/toil-tracker:latest --help
```

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Please ensure tests pass before submitting:

```bash
pip install toil-tracker
pytest -v
ruff check .
```

## 🔗 Links

- **PyPI**: [https://pypi.org/project/toil-tracker/](https://pypi.org/project/toil-tracker/)
- **GitHub**: [https://github.com/SanjaySundarMurthy/toil-tracker](https://github.com/SanjaySundarMurthy/toil-tracker)
- **Issues**: [https://github.com/SanjaySundarMurthy/toil-tracker/issues](https://github.com/SanjaySundarMurthy/toil-tracker/issues)