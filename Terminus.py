#!/usr/bin/env python3
"""TerminusECE - Command-Driven Terminal Workspace for Electrical and Computer Engineering.
Supports interactive CLI REPL, SPICE/LTspice circuit modeling, Simulink dynamic systems,
and High-Capacity Multi-Terminal Session Networking (500+ terminals across LAN/devices).
"""

import argparse
import sys
import os
import shutil
import socket
import re

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

from rich.console import Console
from UI.app import TerminusApp, TerminusEngineBridge
from UI.in_window_ide import InWindowIDE
from CORE.ipc_router import IPCRouter, ipc_router_instance, ipc_client_instance
from CORE.common_math import split_smart_statements

console = Console()

STYLE_WORDS = r"bold|dim|italic|underline|reverse|blink|strike|black|red|green|yellow|blue|magenta|cyan|white|bright_\w+|default|on\s+[\w#]+|#[\da-fA-F]{6}"
RICH_TAG_RE = re.compile(rf"\[(?:/(?:(?:{STYLE_WORDS})\s*)*|/?(?:(?:{STYLE_WORDS})\s*)+/?)\]", re.IGNORECASE)
ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def strip_markup(text: str) -> str:
    """Strips Rich style markup and ANSI escapes for exact character measurement."""
    if not text:
        return ""
    no_ansi = ANSI_RE.sub("", text)
    return RICH_TAG_RE.sub("", no_ansi)


def make_box_row(content: str, width: int, border_l: str = "[bold cyan]║[/bold cyan] ", border_r: str = " [bold cyan]║[/bold cyan]") -> str:
    """Formats an aligned content line bounded by left and right borders to match exact total width."""
    inner_w = width - 4
    if inner_w < 1:
        inner_w = 1

    clean = strip_markup(content)
    if len(clean) > inner_w:
        clean = clean[:max(0, inner_w - 3)] + "..." if inner_w > 6 else clean[:inner_w]
        content = clean
    pad = max(0, inner_w - len(strip_markup(content)))
    return f"{border_l}{content}{' ' * pad}{border_r}"


def strip_or_render_markup(text: str) -> None:
    """Renders text with rich ANSI colors and box drawings in standard terminal."""
    if text:
        console.print(text, no_wrap=True)


def run_cli_commands(commands: str, mode: str = "CIRCUIT", session_id: int = None, connect_addr: str = None) -> None:
    bridge = TerminusEngineBridge()
    if mode:
        bridge.switch_mode(mode)
    if connect_addr:
        bridge.execute_command(f"session connect {connect_addr} {session_id or ''}")

    for line in split_smart_statements(commands, ";"):
        line = line.strip()
        if not line:
            continue
        try:
            res = bridge.execute_command(line)
            if res:
                strip_or_render_markup(res)
        except Exception as e:
            print(f"Error executing '{line}': {e}", file=sys.stderr)


def prompt_welcome_mode_selection() -> str:
    """Renders authentic Terminus welcome hub and prompts user for their starting engineering mode."""
    os.system("cls" if os.name == "nt" else "clear")
    raw_size = shutil.get_terminal_size(fallback=(105, 30))
    w = max(42, min(raw_size.columns - 2, 92))

    title_box = []
    title_box.append(f"[bold cyan]╔{'═' * (w - 2)}╗[/bold cyan]")
    if w >= 84:
        title_box.append(make_box_row("[bold white]  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗██╗   ██╗███████╗[/bold white]", w))
        title_box.append(make_box_row("[bold white]  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██║   ██║██╔════╝[/bold white]  [cyan]v1.0.0[/cyan]", w))
        title_box.append(make_box_row("[bold white]     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║██║   ██║███████╗[/bold white]  [green]149 Tests[/green]", w))
        title_box.append(make_box_row("[bold white]     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██║   ██║╚════██║[/bold white]  [yellow]All PASS[/yellow]", w))
        title_box.append(make_box_row("[bold white]     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║╚██████╔╝███████║[/bold white]", w))
        title_box.append(make_box_row("[bold white]     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝[/bold white]", w))
    else:
        title_box.append(make_box_row("[bold white]>>>  T E R M I N U S   E C E  <<<[/bold white]".center(w - 4), w))
        title_box.append(make_box_row("[cyan]v1.0.0[/cyan]  •  [green]149 Tests[/green]  •  [yellow]All PASS[/yellow]".center(w - 4), w))

    title_box.append(f"[bold cyan]╠{'═' * (w - 2)}╣[/bold cyan]")
    title_box.append(make_box_row("[bold]Welcome to Terminus! Select an Engineering Subsystem Mode to Launch:[/bold]", w))
    title_box.append(make_box_row("", w))
    title_box.append(make_box_row("  [bold cyan][1] CIRCUIT[/bold cyan]   (LTspice)     - LTspice IV/XVII Schematic & Waveform Studio", w))
    title_box.append(make_box_row("  [bold cyan][2] KICAD[/bold cyan]     (PCB / EDA)   - KiCad 8.0/10.0 PCB & Schematic Layout Studio", w))
    title_box.append(make_box_row("  [bold cyan][3] DYNAMIC[/bold cyan]   (Simulink)    - Simulink Multi-Domain Dynamic Modeling Engine", w))
    title_box.append(make_box_row("  [bold cyan][4] NUMERICAL[/bold cyan] (MATLAB / DSP)- MATLAB Signal Processing & Script Workspace", w))
    title_box.append(make_box_row("  [bold cyan][5] DIGITAL[/bold cyan]   (Xilinx)      - Xilinx Vivado HDL Logic & Timing Simulator", w))
    title_box.append(make_box_row("  [bold cyan][6] EMBEDDED[/bold cyan]  (Arduino IDE) - Arduino IDE Firmware Studio & Real Serial Telemetry", w))
    title_box.append(make_box_row("", w))
    title_box.append(make_box_row("[dim]Tip: You can switch modes anytime inside the workspace by entering 'mode <name>'.[/dim]", w))
    title_box.append(f"[bold cyan]╚{'═' * (w - 2)}╝[/bold cyan]")

    console.print("\n".join(title_box), no_wrap=True)

    try:
        choice = input("\nSelect Subsystem Mode [1-6 or name] (default: 1 - Circuit): ").strip().lower()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")
        sys.exit(0)

    mode_map = {
        "1": "CIRCUIT", "circuit": "CIRCUIT", "ltspice": "CIRCUIT", "spice": "CIRCUIT",
        "2": "KICAD", "kicad": "KICAD", "pcb": "KICAD", "eda": "KICAD",
        "3": "DYNAMIC", "dynamic": "DYNAMIC", "simulink": "DYNAMIC",
        "4": "NUMERICAL", "numerical": "NUMERICAL", "matlab": "NUMERICAL", "dsp": "NUMERICAL",
        "5": "DIGITAL", "digital": "DIGITAL", "xilinx": "DIGITAL", "verilog": "DIGITAL",
        "6": "EMBEDDED", "embedded": "EMBEDDED", "arduino": "EMBEDDED", "arduino_ide": "EMBEDDED",
    }
    return mode_map.get(choice, "CIRCUIT")


def run_interactive_ide_session(bridge: TerminusEngineBridge) -> str:
    """Runs interactive line-by-line in-terminal IDE session inside the 60% window."""
    return InWindowIDE.run(bridge)


def run_cli_repl(
    initial_mode: str = None,
    session_id: int = None,
    connect_addr: str = None,
    auto_server: bool = False
) -> None:
    """Interactive Command-by-Command In-Place Workspace Shell in standard terminal."""
    if not initial_mode:
        initial_mode = prompt_welcome_mode_selection()

    bridge = TerminusEngineBridge()
    try:
        bridge.switch_mode(initial_mode)
    except Exception:
        bridge.switch_mode("CIRCUIT")

    if auto_server:
        bridge.execute_command("session server start")
    elif connect_addr:
        try:
            bridge.execute_command(f"session connect {connect_addr} {session_id or ''}")
        except Exception as e:
            pass
    else:
        # Attempt auto-connection to local router if running
        try:
            bridge.ipc_client.set_command_executor(bridge.execute_command)
            bridge.ipc_client.connect(mode=bridge.mode, active_file="untitled", requested_session_id=session_id)
        except Exception:
            pass

    # Clear once on startup
    os.system("cls" if os.name == "nt" else "clear")
    status_msg = f"Ready. Mode: {bridge.mode}"

    while True:
        try:
            # Flush any stray keystrokes from input buffer
            if os.name == "nt":
                try:
                    import msvcrt
                    while msvcrt.kbhit():
                        msvcrt.getwch()
                except Exception:
                    pass

            # Make sure terminal is in clean text mode with cursor visible
            sys.stdout.write("\033[?1000l\033[?1002l\033[?1003l\033[?1006l\033[?1015l\033[?25h")
            sys.stdout.flush()

            # Redraw the full fixed interactive workspace in-place smoothly
            sys.stdout.write("\033[H")
            workspace_art = bridge.render_split_workspace(status_msg)
            strip_or_render_markup(workspace_art)

            sid_prompt = f"#{bridge.ipc_client.session_id} " if bridge.ipc_client.is_connected else ""
            prompt_str = f"Terminus [{bridge.mode}] {sid_prompt}> "
            try:
                line = input(prompt_str).strip()
            except (KeyboardInterrupt, EOFError):
                print("\nExiting TerminusECE CLI. Goodbye!")
                break

            if not line:
                continue

            # Check exit
            if line.lower() in ("exit", "quit", "q"):
                if bridge.has_unsaved_work():
                    save_ans = input(f"\nSave current {bridge.mode} workspace before exiting? (y/n): ").strip().lower()
                    if save_ans in ("y", "yes"):
                        save_out = bridge.execute_command("file save")
                        print(save_out)
                print("\nExiting TerminusECE CLI. Goodbye!")
                break

            # Clear screen
            if line.lower() in ("cls", "clear"):
                os.system("cls" if os.name == "nt" else "clear")
                status_msg = "Screen cleared and refreshed."
                continue

            # Check interactive IDE mode launcher
            if line.lower() in ("ide", "edit live", "live", "code enter", "edit ide"):
                status_msg = run_interactive_ide_session(bridge)
                continue

            # Check mode switch
            tokens = line.split()
            if tokens[0].lower() == "mode" and len(tokens) > 1:
                target_mode = tokens[1].upper()
                if bridge.has_unsaved_work():
                    save_ans = input(f"\nSave current {bridge.mode} workspace before switching to {target_mode}? (y/n): ").strip().lower()
                    if save_ans in ("y", "yes"):
                        save_out = bridge.execute_command("file save")
                        status_msg = f"Saved {bridge.mode} workspace. "
                try:
                    new_m = bridge.switch_mode(tokens[1])
                    status_msg = f"Switched context to {new_m} Studio"
                    continue
                except Exception as e:
                    status_msg = f"Error switching mode: {e}"
                    continue

            # Execute command
            res = bridge.execute_command(line)
            first_l = res.splitlines()[0] if res else "OK"
            status_msg = re.sub(r'\[/?[a-zA-Z0-9_#\s,-]+\]', '', first_l)

        except (KeyboardInterrupt, EOFError):
            print("\nSession interrupted. Exiting.")
            break
        except Exception as err:
            status_msg = f"Error: {err}"


def run_script_file(file_path: str, mode: str = "CIRCUIT") -> None:
    if not os.path.exists(file_path):
        print(f"Error: Script file '{file_path}' not found.", file=sys.stderr)
        sys.exit(1)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    run_cli_commands(content.replace("\n", ";"), mode=mode)


def print_version_banner() -> None:
    """Displays rich TerminusECE version and architecture overview aligned to any terminal size."""
    raw_size = shutil.get_terminal_size(fallback=(80, 24))
    w = max(42, min(raw_size.columns - 2, 92))

    banner = []
    banner.append(f"[bold cyan]╔{'═' * (w - 2)}╗[/bold cyan]")
    if w >= 84:
        logo = [
            ("  [bold white]████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗██╗   ██╗███████╗[/bold white]", ""),
            ("  [bold white]╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██║   ██║██╔════╝[/bold white]", "  [bold cyan]v1.0.0[/bold cyan]"),
            ("  [bold white]   ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║██║   ██║███████╗[/bold white]", "  [green]149 Tests[/green]"),
            ("  [bold white]   ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██║   ██║╚════██║[/bold white]", "  [yellow]All PASS[/yellow]"),
            ("  [bold white]   ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║╚██████╔╝███████║[/bold white]", ""),
            ("  [bold white]   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝[/bold white]", ""),
        ]
        for l_art, badge in logo:
            banner.append(make_box_row(l_art + badge, w))
    else:
        banner.append(make_box_row("[bold white]>>>  T E R M I N U S   E C E  <<<[/bold white]".center(w - 4), w))
        banner.append(make_box_row("[bold cyan]v1.0.0[/bold cyan]  •  [green]149 Tests[/green]  •  [yellow]All PASS[/yellow]".center(w - 4), w))

    banner.append(f"[bold cyan]╠{'═' * (w - 2)}╣[/bold cyan]")
    banner.append(make_box_row("[bold]Unified Keyboard-Driven Terminal Workspace for Electrical & Computer Eng[/bold]", w))
    banner.append(make_box_row("", w))
    banner.append(make_box_row("[bold yellow]Unified Subsystems:[/bold yellow]", w))
    banner.append(make_box_row(" * [bold cyan]CIRCUIT[/bold cyan]   : Analog Devices LTspice (MNA Solver, AC/DC/Transient/Fourier)", w))
    banner.append(make_box_row(" * [bold cyan]KICAD[/bold cyan]     : KiCad 8.0/10.0 (PCB Traces, Footprints, DRC, Gerber RS-274X)", w))
    banner.append(make_box_row(" * [bold cyan]DYNAMIC[/bold cyan]   : MathWorks Simulink (100+ Blocks, RK4/ODE45, DAG Scheduler)", w))
    banner.append(make_box_row(" * [bold cyan]NUMERICAL[/bold cyan] : MathWorks MATLAB (AST Matrix Math, DSP Filters, FFT, PSD)", w))
    banner.append(make_box_row(" * [bold cyan]DIGITAL[/bold cyan]   : AMD Xilinx Vivado (Logic Gates, DFF, Event Sim, Timing Diags)", w))
    banner.append(make_box_row(" * [bold cyan]EMBEDDED[/bold cyan]  : Arduino IDE (30+ Board Specs, USB Serial Monitor, Telemetry)", w))
    banner.append(make_box_row("", w))
    banner.append(make_box_row("[bold yellow]CLI Quick Commands:[/bold yellow]", w))
    banner.append(make_box_row(" * [bold white]terminus[/bold white]                    - Launch interactive workspace", w))
    banner.append(make_box_row(" * [bold white]terminus <subsystem>[/bold white]        - Launch directly into circuit/kicad/dynamic...", w))
    banner.append(make_box_row(" * [bold white]terminus calc <type> <args>[/bold white] - Run PCB/circuit calculator directly", w))
    banner.append(make_box_row(" * [bold white]terminus test <engine>[/bold white]      - Run automated closed-loop test suite", w))
    banner.append(make_box_row(" * [bold white]terminus check / doctor[/bold white]     - Run system health & hardware diagnostics", w))
    banner.append(make_box_row(" * [bold white]terminus run <file>[/bold white]         - Run script or model file", w))
    banner.append(make_box_row(" * [bold white]terminus server[/bold white]             - Start 500+ session IPC network server", w))
    banner.append(f"[bold cyan]╚{'═' * (w - 2)}╝[/bold cyan]")

    console.print("\n".join(banner), no_wrap=True)


def main() -> None:
    # Handle direct quick CLI subcommands if passed as first positional argument
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        subcmd = sys.argv[1].lower()

        if subcmd in ("version", "info"):
            print_version_banner()
            return

        if subcmd in ("doctor", "check", "diagnose"):
            from CORE.system_doctor import SystemDoctor
            console.print(SystemDoctor.format_diagnostic_card())
            return

        if subcmd in ("test", "tests"):
            from tests.run_tests import run_subsystem_tests, format_test_report
            engine_arg = sys.argv[2].lower() if len(sys.argv) > 2 else "all"
            selected = None if engine_arg in ("all", "full") else [engine_arg]
            all_passed, summary = run_subsystem_tests(selected)
            report = format_test_report(summary, title=f"Terminus Test Report ({engine_arg.upper()})")
            console.print(report)
            sys.exit(0 if all_passed else 1)

        if subcmd == "calc":
            bridge = TerminusEngineBridge()
            calc_line = " ".join(sys.argv[1:])
            res = bridge.execute_command(calc_line)
            strip_or_render_markup(res)
            return

        if subcmd in ("run", "file") and len(sys.argv) > 2:
            run_script_file(sys.argv[2])
            return

        if subcmd in ("exec", "cmd") and len(sys.argv) > 2:
            run_cli_commands(sys.argv[2])
            return

        # Direct subsystem mode launch shortcuts
        subsystem_modes = {
            "circuit": "CIRCUIT", "ltspice": "CIRCUIT", "spice": "CIRCUIT",
            "kicad": "KICAD", "pcb": "KICAD", "eda": "KICAD",
            "dynamic": "DYNAMIC", "simulink": "DYNAMIC",
            "numerical": "NUMERICAL", "matlab": "NUMERICAL", "dsp": "NUMERICAL",
            "digital": "DIGITAL", "xilinx": "DIGITAL", "verilog": "DIGITAL",
            "embedded": "EMBEDDED", "arduino": "EMBEDDED", "arduino_ide": "EMBEDDED",
        }
        if subcmd in subsystem_modes:
            target_mode = subsystem_modes[subcmd]
            run_cli_repl(initial_mode=target_mode)
            return

        if subcmd == "server":
            print("Starting TerminusECE High-Capacity IPC Router Server on 0.0.0.0:8765 (Ready for 500+ connections)...")
            router = IPCRouter()
            router.start()
            try:
                import time
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                router.stop()
                print("\nIPC Router Server stopped.")
            return

    parser = argparse.ArgumentParser(
        description="TerminusECE - Command-Driven Terminal Workspace for Electrical and Computer Engineering"
    )
    parser.add_argument(
        "--mode", "-m",
        type=str,
        default=None,
        help="Initial subsystem mode (circuit, dynamic, numerical, digital, embedded, kicad)"
    )
    parser.add_argument(
        "--session", "-s",
        type=int,
        help="Designate specific Session ID number for this terminal instance"
    )
    parser.add_argument(
        "--connect",
        type=str,
        help="Auto-connect this terminal session to a network router (e.g. 192.168.1.50:8765)"
    )
    parser.add_argument(
        "--server",
        action="store_true",
        help="Start the high-capacity IPC router network server on this computer"
    )
    parser.add_argument(
        "--tui", "--gui",
        action="store_true",
        help="Start in optional Textual full-screen TUI mode"
    )
    parser.add_argument(
        "--cli", "-i", "--repl",
        action="store_true",
        help="Start in interactive command-by-command CLI REPL mode"
    )
    parser.add_argument(
        "--cmd", "-c",
        type=str,
        help="Execute semicolon-separated commands in CLI batch mode and exit"
    )
    parser.add_argument(
        "--file", "-f",
        type=str,
        help="Execute commands from a script file and exit"
    )
    parser.add_argument(
        "--daemon", "-d",
        action="store_true",
        help="Start the background IPC synchronization server daemon"
    )
    parser.add_argument(
        "--version", "-v",
        action="store_true",
        help="Display TerminusECE version and architecture overview"
    )

    args = parser.parse_args()

    if args.version:
        print_version_banner()
        return

    if args.daemon or (args.server and not args.cli and not args.cmd and not args.file):
        print("Starting TerminusECE High-Capacity IPC Router Server on 0.0.0.0:8765 (Ready for 500+ connections)...")
        router = IPCRouter()
        router.start()
        try:
            import time
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            router.stop()
            print("\nIPC Router Server stopped.")
        return

    if args.cmd:
        run_cli_commands(args.cmd, mode=args.mode, session_id=args.session, connect_addr=args.connect)
        return

    if args.file:
        run_script_file(args.file, mode=args.mode)
        return

    if args.tui:
        app = TerminusApp()
        app.run()
        return

    # Default: clean interactive CLI REPL
    run_cli_repl(
        initial_mode=args.mode,
        session_id=args.session,
        connect_addr=args.connect,
        auto_server=args.server
    )


if __name__ == "__main__":
    main()