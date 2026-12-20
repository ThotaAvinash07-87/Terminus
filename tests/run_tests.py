"""TerminusECE Closed-Loop Automated Test Runner.

Provides structured, high-visibility test execution across all engineering engines:
- Circuit (LTspice MNA & SPICE Models)
- KiCad EDA (Schematic, PCB, DRC, Gerber)
- Dynamic Systems (Simulink Blocks, Solvers, State-Space)
- Numerical & DSP (MATLAB AST, FFT, Filters, Transforms)
- Digital Logic (HDL Gates, Event Simulator, Timing)
- Embedded Workbench (MCU Core, Serial Monitor, Virtual Devices)
- Core Infrastructure (IPC Router, ASCII Canvas, Vector PNG Renderer, Exporters)
"""

from __future__ import annotations
import sys
import os
import time
import unittest
from typing import Any, Dict, List, Optional, Tuple

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

SUBSYSTEM_MAP = {
    "circuit": [
        "tests.test_circuit_and_multiterminal_network",
    ],
    "kicad": [
        "tests.test_kicad_and_paper_schematics",
    ],
    "dynamic": [
        "tests.test_dynamic_systems_blocks",
        "tests.test_simulink_comprehensive_library",
        "tests.test_simulink_frontend_workflow",
    ],
    "numerical": [
        "tests.test_matlab_dsp_and_figure_renderer",
    ],
    "embedded": [
        "tests.test_embedded_workbench",
        "tests.test_real_embedded_ide",
    ],
    "core": [
        "tests.test_interactive_split_workspace_and_png",
        "tests.test_room_lib_and_universal_export",
    ],
    "integration": [
        "tests.test_all_engines",
        "tests.test_edge_cases",
    ],
}


class TerminusTestResult(unittest.TestResult):
    """Custom TestResult collecting detailed execution metrics."""

    def __init__(self):
        super().__init__()
        self.successes: List[unittest.TestCase] = []
        self.test_timings: Dict[str, float] = {}
        self._current_start: float = 0.0

    def startTest(self, test: unittest.TestCase):
        super().startTest(test)
        self._current_start = time.perf_counter()

    def addSuccess(self, test: unittest.TestCase):
        super().addSuccess(test)
        elapsed = time.perf_counter() - self._current_start
        self.successes.append(test)
        self.test_timings[test.id()] = elapsed

    def addFailure(self, test: unittest.TestCase, err):
        super().addFailure(test, err)
        elapsed = time.perf_counter() - self._current_start
        self.test_timings[test.id()] = elapsed

    def addError(self, test: unittest.TestCase, err):
        super().addError(test, err)
        elapsed = time.perf_counter() - self._current_start
        self.test_timings[test.id()] = elapsed


def run_subsystem_tests(subsystems: Optional[List[str]] = None, verbose: bool = False) -> Tuple[bool, Dict[str, Any]]:
    """Runs tests for specified subsystems and returns pass/fail and statistics."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    selected_subsystems = subsystems if subsystems else list(SUBSYSTEM_MAP.keys())
    subsystem_results: Dict[str, Dict[str, Any]] = {}

    total_tests = 0
    total_passed = 0
    total_failed = 0
    total_errors = 0
    start_total_time = time.perf_counter()

    for sub_name in selected_subsystems:
        modules = SUBSYSTEM_MAP.get(sub_name.lower())
        if not modules:
            continue

        sub_suite = unittest.TestSuite()
        for mod in modules:
            try:
                loaded = loader.loadTestsFromName(mod)
                sub_suite.addTests(loaded)
            except Exception as e:
                console.print(f"[bold red]Failed to load test module {mod}:[/bold red] {e}")

        result = TerminusTestResult()
        t0 = time.perf_counter()
        sub_suite.run(result)
        elapsed = time.perf_counter() - t0

        passed_count = len(result.successes)
        failed_count = len(result.failures)
        error_count = len(result.errors)
        count = result.testsRun

        subsystem_results[sub_name] = {
            "tests": count,
            "passed": passed_count,
            "failed": failed_count,
            "errors": error_count,
            "elapsed": elapsed,
            "failures_detail": result.failures,
            "errors_detail": result.errors,
        }

        total_tests += count
        total_passed += passed_count
        total_failed += failed_count
        total_errors += error_count

    total_elapsed = time.perf_counter() - start_total_time
    all_passed = (total_failed == 0 and total_errors == 0 and total_tests > 0)

    summary = {
        "all_passed": all_passed,
        "total_tests": total_tests,
        "total_passed": total_passed,
        "total_failed": total_failed,
        "total_errors": total_errors,
        "total_elapsed": total_elapsed,
        "subsystems": subsystem_results,
    }

    return all_passed, summary


def format_test_report(summary: Dict[str, Any], title: str = "Terminus Closed-Loop Test Suite") -> str:
    """Renders rich test summary table."""
    table = Table(title=f"🔬 {title}", show_header=True, header_style="bold cyan")
    table.add_column("Subsystem", style="bold white", width=16)
    table.add_column("Discipline / Modules", style="dim", width=34)
    table.add_column("Tests", justify="right", width=8)
    table.add_column("Passed", justify="right", style="green", width=8)
    table.add_column("Failed", justify="right", style="red", width=8)
    table.add_column("Duration", justify="right", style="yellow", width=10)
    table.add_column("Status", justify="center", width=12)

    discipline_map = {
        "circuit": "LTspice MNA & SPICE Models",
        "kicad": "KiCad PCB, Schematics & DRC",
        "dynamic": "Simulink Blocks & Solvers",
        "numerical": "MATLAB DSP & Transforms",
        "embedded": "Arduino MCU & Serial Telemetry",
        "core": "IPC Router, Canvas, PNG Export",
        "integration": "Cross-Engine & Edge Cases",
    }

    for sub_name, data in summary["subsystems"].items():
        status_badge = "[bold green]PASS ✓[/bold green]" if data["failed"] == 0 and data["errors"] == 0 else "[bold red]FAIL ✗[/bold red]"
        table.add_row(
            sub_name.upper(),
            discipline_map.get(sub_name.lower(), "Core Module"),
            str(data["tests"]),
            str(data["passed"]),
            str(data["failed"] + data["errors"]),
            f"{data['elapsed']:.2f}s",
            status_badge
        )

    table.add_section()
    overall_status = "[bold green]ALL PASS ✓[/bold green]" if summary["all_passed"] else "[bold red]FAILURES ✗[/bold red]"
    table.add_row(
        "TOTAL",
        "Complete ECE Engineering Suite",
        str(summary["total_tests"]),
        str(summary["total_passed"]),
        str(summary["total_failed"] + summary["total_errors"]),
        f"{summary['total_elapsed']:.2f}s",
        overall_status
    )

    with console.capture() as capture:
        console.print(table)
        if not summary["all_passed"]:
            console.print("\n[bold red]Detailed Failures:[/bold red]")
            for sub_name, data in summary["subsystems"].items():
                for test, err in data["failures_detail"]:
                    console.print(f"  [red]FAIL:[/red] {test.id()}\n[dim]{err}[/dim]")
                for test, err in data["errors_detail"]:
                    console.print(f"  [red]ERROR:[/red] {test.id()}\n[dim]{err}[/dim]")

    return capture.get()


def main():
    import argparse
    parser = argparse.ArgumentParser(description="TerminusECE Closed-Loop Automated Test Suite")
    parser.add_argument(
        "--engine", "-e",
        choices=["circuit", "kicad", "dynamic", "numerical", "embedded", "core", "integration", "all"],
        default="all",
        help="Subsystem engine to test (default: all)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose test output"
    )

    args = parser.parse_args()
    selected = None if args.engine == "all" else [args.engine]

    console.print(f"[bold cyan]Running TerminusECE Closed-Loop Automated Tests ({args.engine.upper()})...[/bold cyan]")
    all_passed, summary = run_subsystem_tests(selected, verbose=args.verbose)
    report = format_test_report(summary, title=f"Terminus Test Report ({args.engine.upper()})")
    console.print(report)

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
