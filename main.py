"""Launch CampusSolve desktop dashboard (or terminal mode with --cli)."""
import argparse


def run_cli():
    from campussolve.cli import App
    App().run()


def main():
    parser = argparse.ArgumentParser(description="CampusSolve Student Performance Analyzer")
    parser.add_argument("--cli", action="store_true", help="use the terminal menu instead of the desktop dashboard")
    args = parser.parse_args()
    if args.cli:
        run_cli()
        return
    try:
        from tkinter import TclError
    except ImportError as exc:
        print(f"Tkinter is unavailable ({exc}). Opening terminal mode instead.")
        run_cli()
        return
    try:
        from campussolve.gui import launch_gui
        launch_gui()
    except (ImportError, RuntimeError, TclError) as exc:
        print(f"Desktop interface could not start ({exc}). Opening terminal mode instead.")
        run_cli()


if __name__ == "__main__":
    main()
