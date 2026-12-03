import argparse
import sys
from pathlib import Path
from . import __version__
from .translator import translate_source
from .runtime import new_namespace, run_python_code
from .errors import report_error
from .messages import message

def shell(debug=False, mode="kirsehir"):
    namespace = new_namespace()
    buffer = []
    print(message("start", mode))
    print("ReisCode konsolu | Boş satır: çalıştır | Ctrl+C: çık")
    while True:
        try:
            line = input("... " if buffer else "reis> ")
        except (EOFError, KeyboardInterrupt):
            print("\n" + message("exit", mode))
            return 0
        if line.strip():
            buffer.append(line)
        elif buffer:
            try:
                run_python_code(translate_source("\n".join(buffer)+"\n"),
                                namespace=namespace)
            except Exception as exc:
                report_error(exc, debug, mode)
            buffer.clear()

def main(argv=None):
    parser = argparse.ArgumentParser(description="ReisCode: Türkçe + Python")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--mode", choices=("kirsehir", "reis", "plain"), default="kirsehir", help="Mesaj tarzı")
    parser.add_argument("command", nargs="?", default="shell")
    parser.add_argument("file", nargs="?")
    args = parser.parse_args(argv)
    if args.command == "shell" and args.file is None:
        return shell(args.debug, args.mode)
    if args.command not in ("run", "translate", "check"):
        if args.file is not None:
            parser.error("Geçersiz komut")
        args.file, args.command = args.command, "run"
    if not args.file:
        parser.error("Dosya adı gerekli")
    path = Path(args.file)
    if not path.suffix:
        path = path.with_suffix(".reis")
    try:
        code = translate_source(path.read_text(encoding="utf-8"))
        if args.command == "translate":
            print(code, end="" if code.endswith("\n") else "\n")
        elif args.command == "check":
            compile(code, str(path), "exec")
            print(message("success", args.mode))
        else:
            namespace = new_namespace()
            namespace["__file__"] = str(path.resolve())
            run_python_code(code, str(path), namespace)
        return 0
    except Exception as exc:
        report_error(exc, args.debug, args.mode)
        return 1
