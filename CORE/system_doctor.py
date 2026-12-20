"""CORE/system_doctor.py - Diagnostic Health Checker & Environment Verification for TerminusECE.

Checks Python platform, required/optional dependencies, hardware USB serial ports,
storage directory permissions, IPC networking readiness, and graphic display capabilities.
"""

from __future__ import annotations
import sys
import os
import shutil
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import socket
import importlib
import importlib.metadata
from typing import Dict, List, Optional, Tuple, Any

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console(force_terminal=True, legacy_windows=False)


class SystemDoctor:
    """Diagnoses host environment and hardware links for TerminusECE."""

    @staticmethod
    def run_diagnostics() -> Dict[str, Any]:
        """Runs complete diagnostic suite and returns structured report."""
        report = {
            "python": SystemDoctor._check_python(),
            "dependencies": SystemDoctor._check_dependencies(),
            "storage": SystemDoctor._check_storage(),
            "serial": SystemDoctor._check_serial(),
            "network": SystemDoctor._check_ipc_network(),
            "terminal": SystemDoctor._check_terminal(),
        }
        return report

    @staticmethod
    def _check_python() -> Dict[str, Any]:
        v = sys.version_info
        ver_str = f"{v.major}.{v.minor}.{v.micro}"
        is_supported = (v.major == 3 and v.minor >= 8)
        return {
            "version": ver_str,
            "supported": is_supported,
            "executable": sys.executable,
            "platform": sys.platform,
        }

    @staticmethod
    def _check_dependencies() -> List[Dict[str, Any]]:
        packages = [
            ("rich", "rich", "Core Rich Terminal UI & ANSI Rendering", True),
            ("numpy", "numpy", "Linear Algebra & Numerical Matrix Engine", True),
            ("scipy", "scipy", "MNA Solver, ODE Solvers & DSP Filters", True),
            ("matplotlib", "matplotlib", "300 DPI Publication Vector PNG Figure Generator", False),
            ("PIL", "Pillow", "Pillow 24-bit Truecolor Terminal Previewer", False),
            ("serial", "pyserial", "pyserial Physical USB Serial Monitor & Hardware Flasher", False),
            ("textual", "textual", "Textual Full-Screen TUI Engine", False),
        ]
        results = []
        for pkg_name, dist_name, desc, is_required in packages:
            try:
                mod = importlib.import_module(pkg_name)
                ver = getattr(mod, "__version__", None)
                if not ver:
                    try:
                        ver = importlib.metadata.version(dist_name)
                    except importlib.metadata.PackageNotFoundError:
                        ver = "Installed"
                results.append({
                    "package": pkg_name,
                    "description": desc,
                    "installed": True,
                    "version": ver,
                    "required": is_required,
                })
            except ImportError:
                results.append({
                    "package": pkg_name,
                    "description": desc,
                    "installed": False,
                    "version": "Not installed",
                    "required": is_required,
                })
        return results

    @staticmethod
    def _check_storage() -> Dict[str, Any]:
        try:
            from CORE.storage_manager import StorageManager
            mgr = StorageManager.get_instance()
            root = mgr.root_dir
            exists = os.path.isdir(root)
            writable = False
            if exists:
                test_file = os.path.join(root, ".write_test")
                try:
                    with open(test_file, "w") as f:
                        f.write("ok")
                    os.remove(test_file)
                    writable = True
                except Exception:
                    writable = False
            return {
                "root": root,
                "exists": exists,
                "writable": writable,
                "status": "Ready" if (exists and writable) else "Write Error"
            }
        except Exception as e:
            return {"root": "Unknown", "exists": False, "writable": False, "status": str(e)}

    @staticmethod
    def _check_serial() -> List[Dict[str, str]]:
        devices = []
        try:
            from Engines.Embedded.usb_manager import USBPortManager
            ports = USBPortManager.scan_ports()
            for p in ports:
                devices.append({
                    "port": p.port,
                    "description": p.description,
                    "board_hint": p.detected_board_hint or "Generic Serial Device",
                })
        except Exception:
            pass
        return devices

    @staticmethod
    def _check_ipc_network() -> Dict[str, Any]:
        port = 8765
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.3)
        is_port_in_use = False
        try:
            res = sock.connect_ex(("127.0.0.1", port))
            if res == 0:
                is_port_in_use = True
        except Exception:
            pass
        finally:
            sock.close()

        return {
            "default_port": port,
            "router_running": is_port_in_use,
            "status": "Active Router Server Detected" if is_port_in_use else "Port 8765 Free (Ready to host)",
        }

    @staticmethod
    def _check_terminal() -> Dict[str, Any]:
        size = shutil.get_terminal_size(fallback=(105, 30))
        return {
            "columns": size.columns,
            "rows": size.lines,
            "color_support": console.color_system or "Standard ANSI",
            "adequate_size": size.columns >= 80 and size.lines >= 24,
        }

    @staticmethod
    def format_diagnostic_card(report: Optional[Dict[str, Any]] = None) -> str:
        """Formats the diagnostics report into a clean, human-readable, responsive card."""
        if not report:
            report = SystemDoctor.run_diagnostics()

        raw_size = shutil.get_terminal_size(fallback=(80, 24))
        w = min(max(44, raw_size.columns - 4), 76)
        inner_w = w - 6  # accounting for "║  " and "  ║"

        def _row(label: str, val: str, status: str = "") -> str:
            """Formats an aligned row inside the box."""
            stat_str = f" [{status}]" if status else ""
            max_val_w = max(10, inner_w - len(label) - len(stat_str) - 2)
            val_clean = val[:max_val_w]
            space = inner_w - len(label) - len(val_clean) - len(stat_str)
            if space < 1:
                space = 1
            line_txt = f"{label}{val_clean}{' ' * space}{stat_str}"
            # Ensure exact length
            line_txt = line_txt[:inner_w].ljust(inner_w)
            return f"║  {line_txt}  ║"

        def _section_header(title: str) -> str:
            t = f"── {title} "
            t_padded = t + ("─" * max(0, inner_w - len(t)))
            return f"║  {t_padded[:inner_w]}  ║"

        lines = [
            "╔" + "═" * (w - 2) + "╗",
            f"║{'TerminusECE System Health Diagnostics'.center(w - 2)}║",
            "╠" + "═" * (w - 2) + "╣",
        ]

        # 1. Python Environment
        py = report["python"]
        lines.append(_section_header("1. Python Runtime Environment"))
        lines.append(_row("Python Version : ", f"{py['version']} ({py['platform']})", "OK" if py["supported"] else "FAIL (Need 3.8+)"))
        lines.append(_row("Interpreter    : ", py["executable"][-35:]))
        lines.append(f"║{' ' * (w - 2)}║")

        # 2. Terminal Console
        term = report["terminal"]
        lines.append(_section_header("2. Terminal Geometry & Display"))
        lines.append(_row("Window Size    : ", f"{term['columns']} cols x {term['rows']} rows", "OPTIMAL" if term["adequate_size"] else "COMPACT"))
        lines.append(_row("Color Support  : ", str(term["color_support"]), "OK"))
        lines.append(f"║{' ' * (w - 2)}║")

        # 3. Required Packages
        lines.append(_section_header("3. Required Computational Packages"))
        all_req_ok = True
        for dep in report["dependencies"]:
            if dep["required"]:
                stat = "OK" if dep["installed"] else "MISSING"
                if not dep["installed"]:
                    all_req_ok = False
                v_str = f"v{dep['version']}" if dep["installed"] else "Not Found"
                lines.append(_row(f"• {dep['package']:<12} : ", f"{dep['description'][:24]} ({v_str})", stat))
        lines.append(f"║{' ' * (w - 2)}║")

        # 4. Optional Tools
        lines.append(_section_header("4. Optional Graphics & Hardware Tools"))
        for dep in report["dependencies"]:
            if not dep["required"]:
                stat = "ACTIVE" if dep["installed"] else "OPTIONAL"
                v_str = f"v{dep['version']}" if dep["installed"] else "Install via [full]"
                lines.append(_row(f"• {dep['package']:<12} : ", f"{dep['description'][:24]} ({v_str})", stat))
        lines.append(f"║{' ' * (w - 2)}║")

        # 5. Storage & IPC
        lines.append(_section_header("5. Project Storage & IPC Network"))
        st = report["storage"]
        lines.append(_row("Project Storage: ", "Documents/Terminus Files/", "READY" if st["writable"] else "ERROR"))
        net = report["network"]
        net_stat = "ACTIVE" if net["router_running"] else "READY"
        lines.append(_row("IPC Signal Bus : ", f"Port {net['default_port']} (500+ sessions)", net_stat))
        lines.append(f"║{' ' * (w - 2)}║")

        # 6. Hardware Serial Ports
        lines.append(_section_header("6. Detected Serial / COM Ports"))
        devs = report["serial"]
        if devs:
            for d in devs[:4]:
                is_bt = "bluetooth" in d["description"].lower()
                port_stat = "BT-COM" if is_bt else "USB-MCU"
                lines.append(_row(f"• {d['port']:<6}       : ", f"{d['description'][:30]}", port_stat))
        else:
            lines.append(_row("Serial Ports   : ", "No serial devices plugged in", "STANDBY"))

        # Footer
        lines.append("╠" + "═" * (w - 2) + "╣")
        storage_ok = bool(st.get("writable"))
        if all_req_ok and storage_ok:
            health_msg = "ALL SYSTEMS READY: 6 ECE Disciplines Operational"
        elif not all_req_ok:
            health_msg = "ACTION REQUIRED: Install missing core packages"
        else:
            health_msg = "ACTION REQUIRED: Project storage not writable"
        lines.append(f"║{health_msg.center(w - 2)}║")
        lines.append("╚" + "═" * (w - 2) + "╝")

        return "\n".join(lines)


def main():
    console.print(SystemDoctor.format_diagnostic_card())


if __name__ == "__main__":
    main()
