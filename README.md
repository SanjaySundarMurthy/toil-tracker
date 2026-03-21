# ⚙️ toil-tracker

[![CI](https://github.com/SanjaySundarMurthy/toil-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/SanjaySundarMurthy/toil-tracker/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/toil-tracker)](https://pypi.org/project/toil-tracker/)
[![PyPI](https://img.shields.io/pypi/v/toil-tracker)](https://pypi.org/project/toil-tracker/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**SRE toil measurement and automation opportunity identifier.**

Analyzes operational toil from YAML inventories against **10 rules** (TOIL-001 → TOIL-010), calculates automation ROI, enforces toil budgets, and produces rich terminal, JSON, or HTML reports — giving SRE teams a data-driven path to eliminate manual work.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| **10 Analysis Rules** | TOIL-001 to TOIL-010 covering frequency, ROI, incidents, deployments, access, scaling, and budget |
| **Automation ROI** | Calculates months-to-payback for every automatable task |
| **Toil Budget** | Flags when total toil exceeds 50% of team capacity (SRE golden rule) |
| **10 Toil Categories** | Manual intervention, repetitive tasks, incident response, deployment, scaling, monitoring, access management, data management, certificate rotation, configuration |
| **Health Score & Grading** | 0–100 health score with A/B/C/D/F grading |
| **3 Output Formats** | Rich terminal tables, JSON export, HTML report |
| **CI/CD Gate** | `--fail-on` flag for pipeline quality gates |
| **Custom Capacity** | `--capacity` flag to set team-specific annual hours |
| **File Output** | `-o` flag to write reports directly to files |
| **Built-in Demo** | Instantly see results with 8 sample SRE tasks |

---

## 📦 Installation

```bash
pip install toil-tracker
```

**From source:**

```bash
git clone https://github.com/SanjaySundarMurthy/toil-tracker.git
cd toil-tracker
pip install -e ".[dev]"
```

---

## 🚀 Usage

```bash
# Analyze a toil inventory
toil-tracker analyze toil-inventory.yaml

# JSON output
toil-tracker analyze toil-inventory.yaml --format json

# HTML report to file
toil-tracker analyze toil-inventory.yaml --format html -o report.html

# Fail CI on critical findings
toil-tracker analyze toil-inventory.yaml --fail-on critical

# Custom team capacity (e.g. 4 engineers × 2080 hrs)
toil-tracker analyze toil-inventory.yaml --capacity 8320

# Run built-in demo
toil-tracker demo

# Demo with JSON output
toil-tracker demo --format json

# List all 10 rules
toil-tracker rules
```

---

## 📋 Command Reference

### `toil-tracker analyze`

Analyze a toil inventory YAML file for automation opportunities.

```
toil-tracker analyze <INVENTORY_FILE> [OPTIONS]

Options:
  --format [terminal|json|html]            Output format (default: terminal)
  --fail-on [critical|high|medium|low]     Exit code 1 if findings at severity
  --output, -o FILE                        Write report to file
  --capacity FLOAT                         Annual team capacity in hours (default: 2080)
```

### `toil-tracker demo`

Run analysis on a built-in sample inventory (8 SRE tasks).

```
toil-tracker demo [OPTIONS]

Options:
  --format [terminal|json|html]   Output format (default: terminal)
```

### `toil-tracker rules`

Display all 10 toil analysis rules with severities and descriptions.

```
toil-tracker rules
```

---

## 📏 Rules

| Rule | Severity | Title | Trigger |
|------|----------|-------|---------|
| TOIL-001 | 🔴 CRITICAL | High-Frequency Manual Task | Task runs daily or hourly and is automatable |
| TOIL-002 | 🟠 HIGH | High Annual Time Investment | Task consumes >200 hours/year |
| TOIL-003 | 🟠 HIGH | Quick Automation ROI | Automation pays for itself in ≤3 months |
| TOIL-004 | 🟡 MEDIUM | Multi-Person Toil | Task requires >1 team member and is automatable |
| TOIL-005 | 🟠 HIGH | Incident-Related Toil | Incident response task that could be automated |
| TOIL-006 | 🟡 MEDIUM | Deployment Toil | Manual deployment steps that should be in CI/CD |
| TOIL-007 | 🟡 MEDIUM | Access Management Toil | Manual access provisioning/deprovisioning |
| TOIL-008 | 🟠 HIGH | Scaling Toil | Manual scaling that should be autoscaled |
| TOIL-009 | 🔵 LOW | Low Automation Potential Task | Low automation potential but >50 hours/year |
| TOIL-010 | 🔴 CRITICAL | Toil Budget Exceeded | Total toil >50% of team capacity |

---

## 📊 Health Score & Grading

Health score starts at **100** and penalties are applied per finding:

| Severity | Penalty |
|----------|---------|
| 🔴 CRITICAL | −15 points |
| 🟠 HIGH | −10 points |
| 🟡 MEDIUM | −5 points |
| 🔵 LOW | −2 points |
| ⚪ INFO | 0 points |

**Grading scale:**

| Score | Grade |
|-------|-------|
| 90–100 | **A** |
| 80–89 | **B** |
| 70–79 | **C** |
| 60–69 | **D** |
| 0–59 | **F** |

---

## 📄 Inventory File Format

Create a YAML file describing your team's operational tasks:

```yaml
tasks:
  - name: Manual deployments
    description: SSH into servers and run deployment scripts manually
    category: deployment          # See categories below
    frequency: daily              # hourly|daily|weekly|monthly|quarterly|ad_hoc
    duration_minutes: 45          # Time per occurrence in minutes
    team_size: 2                  # People required per occurrence
    is_automatable: true          # Can this be automated?
    automation_potential: high    # high|medium|low|none
    automation_effort_hours: 80   # Estimated hours to build automation
    owner: platform-team
    service: web-app
    labels:
      env: production
      priority: p1

  - name: SSL certificate renewal
    description: Manually renew and deploy SSL certificates
    category: certificate_rotation
    frequency: monthly
    duration_minutes: 120
    team_size: 2
    is_automatable: true
    automation_potential: high
    automation_effort_hours: 30
    owner: security-team
    service: all-services
```

### Supported Categories

| Category | Description |
|----------|-------------|
| `manual_intervention` | General manual operational tasks |
| `repetitive_task` | Recurring routine tasks |
| `incident_response` | Manual incident handling and recovery |
| `deployment` | Manual deployment operations |
| `scaling` | Manual scaling of resources |
| `monitoring` | Manual monitoring and alerting tasks |
| `access_management` | User provisioning and access control |
| `data_management` | Data operations (log rotation, backups, etc.) |
| `certificate_rotation` | Certificate renewal and deployment |
| `configuration` | Configuration management and drift remediation |

### Frequency Multipliers

| Frequency | Annual Occurrences |
|-----------|--------------------|
| `hourly` | 8,760 |
| `daily` | 365 |
| `weekly` | 52 |
| `monthly` | 12 |
| `quarterly` | 4 |
| `ad_hoc` | 12 (estimated) |

---

## 🧪 Test Suite

**38 tests** covering models, parser, analyzer (all 10 rules), CLI commands, and export formats:

```bash
pip install -e ".[dev]"
pytest -v
```

```
tests/test_models.py       — 12 tests (ToilTask, ToilReport, grading, rules)
tests/test_analyzers.py    — 17 tests (parser + all TOIL-001 to TOIL-010 rules)
tests/test_cli.py          —  9 tests (demo, analyze, rules, output, fail-on)
────────────────────────────────────────────────────────────────
38 passed
```

---

## 🐳 Docker

```bash
# Build
docker build -t toil-tracker .

# Run help
docker run --rm toil-tracker --help

# Run demo
docker run --rm toil-tracker demo

# Analyze with volume mount
docker run --rm -v ${PWD}:/workspace toil-tracker analyze /workspace/toil-inventory.yaml

# JSON output to file
docker run --rm -v ${PWD}:/workspace toil-tracker analyze /workspace/toil.yaml --format json -o /workspace/report.json
```

**Multi-stage build** with non-root user for security. See [Dockerfile](Dockerfile).

---

## 🏗️ Project Structure

```
toil-tracker/
├── toil_tracker/
│   ├── __init__.py              # Package version
│   ├── cli.py                   # Click CLI (analyze, demo, rules)
│   ├── models.py                # Data models, enums, 10 TOIL_RULES
│   ├── parser.py                # YAML inventory parser
│   ├── demo.py                  # Built-in demo data (8 tasks)
│   ├── analyzers/
│   │   ├── __init__.py
│   │   └── toil_analyzer.py     # Rule engine (TOIL-001 to TOIL-010)
│   └── reporters/
│       ├── __init__.py
│       ├── terminal_reporter.py # Rich terminal output
│       └── export_reporter.py   # JSON & HTML export
├── tests/
│   ├── conftest.py              # Shared fixtures (7 task types)
│   ├── test_models.py           # Model & rule tests
│   ├── test_analyzers.py        # Parser & analyzer tests
│   └── test_cli.py              # CLI integration tests
├── .github/workflows/ci.yml    # CI: lint + test (Python 3.9–3.12)
├── Dockerfile                   # Multi-stage, non-root
├── pyproject.toml               # Build config & dependencies
├── LICENSE                      # MIT
└── README.md
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

**Before submitting:**

```bash
pip install -e ".[dev]"
pytest -v
ruff check .
```

---

## 🔗 Links

- **PyPI**: [pypi.org/project/toil-tracker](https://pypi.org/project/toil-tracker/)
- **GitHub**: [github.com/SanjaySundarMurthy/toil-tracker](https://github.com/SanjaySundarMurthy/toil-tracker)
- **Issues**: [github.com/SanjaySundarMurthy/toil-tracker/issues](https://github.com/SanjaySundarMurthy/toil-tracker/issues)

---

## 📜 License

MIT — see [LICENSE](LICENSE) for details.

## Author

**Sanjay S** — [GitHub](https://github.com/SanjaySundarMurthy)
