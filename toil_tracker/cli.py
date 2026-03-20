"""CLI entry point for toil-tracker."""
import sys
import click
from rich.console import Console
from rich.table import Table
from .models import TOIL_RULES
from .parser import parse_inventory
from .analyzers.toil_analyzer import analyze_toil
from .reporters.terminal_reporter import print_report
from .reporters.export_reporter import to_json, to_html
from .demo import get_demo_inventory

console = Console()


@click.group()
def cli():
    """⚙️ toil-tracker — SRE toil measurement and automation identifier."""
    pass


@cli.command()
@click.argument("inventory_file", type=click.Path(exists=True))
@click.option("--format", "fmt", type=click.Choice(["terminal", "json", "html"]), default="terminal")
@click.option("--fail-on", type=click.Choice(["critical", "high", "medium", "low"]), default=None)
@click.option("--output", "-o", type=click.Path(), default=None)
@click.option("--capacity", type=float, default=2080.0, help="Team annual capacity in hours (default: 2080)")
def analyze(inventory_file, fmt, fail_on, output, capacity):
    """Analyze toil inventory for automation opportunities."""
    with open(inventory_file, "r") as f:
        content = f.read()
    tasks = parse_inventory(content)
    report = analyze_toil(tasks, capacity)
    _output_report(report, fmt, output)
    if fail_on:
        severity_order = ["critical", "high", "medium", "low"]
        threshold = severity_order.index(fail_on)
        for finding in report.findings:
            if severity_order.index(finding.severity.value) <= threshold:
                sys.exit(1)


@cli.command()
@click.option("--format", "fmt", type=click.Choice(["terminal", "json", "html"]), default="terminal")
def demo(fmt):
    """Run demo with sample toil inventory."""
    content = get_demo_inventory()
    tasks = parse_inventory(content)
    report = analyze_toil(tasks)
    _output_report(report, fmt, None)


@cli.command()
def rules():
    """List all toil analysis rules."""
    table = Table(title="Toil Analysis Rules", show_lines=True)
    table.add_column("Rule ID", style="bold", width=10)
    table.add_column("Severity", width=10)
    table.add_column("Title", width=30)
    table.add_column("Description", width=55)
    for rule_id, rule in TOIL_RULES.items():
        color = {"critical": "red bold", "high": "red", "medium": "yellow", "low": "cyan"}.get(rule["severity"].value, "white")
        table.add_row(rule_id, f"[{color}]{rule['severity'].value.upper()}[/]", rule["title"], rule["description"])
    console.print(table)


def _output_report(report, fmt, output):
    if fmt == "json":
        result = to_json(report)
        if output:
            with open(output, "w") as f:
                f.write(result)
            console.print(f"[green]Report saved to {output}[/]")
        else:
            console.print(result)
    elif fmt == "html":
        result = to_html(report)
        if output:
            with open(output, "w") as f:
                f.write(result)
            console.print(f"[green]Report saved to {output}[/]")
        else:
            console.print(result)
    else:
        print_report(report, console)


if __name__ == "__main__":
    cli()
