import os
import sys
import time
import threading
from datetime import datetime

from colorama import Fore, Style, init
from dotenv import load_dotenv
from search.research import run_research

load_dotenv()  # must run before importing research
init(autoreset=True)



stop_event = threading.Event()


def loading_animation():
    symbols = ["◐", "◓", "◑", "◒"]
    while not stop_event.is_set():
        for symbol in symbols:
            if stop_event.is_set():
                break
            sys.stdout.write(
                f"\r{Fore.RED} {symbol} AI Research Assistant is working..."
                f"{Style.RESET_ALL}"
            )
            sys.stdout.flush()
            time.sleep(0.15)


def clear_line():
    sys.stdout.write("\r" + " " * 60 + "\r")
    sys.stdout.flush()


def save_report(question: str, report: str) -> str:
    os.makedirs("reports", exist_ok=True)
    filename = datetime.now().strftime("reports/report_%Y%m%d_%H%M%S.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Research Question:\n{question}\n\n{report}")
    return filename


def main():
    question = input("\nEnter your question: ").strip()
    if not question:
        print("Please enter a question.")
        return

    print()

    thread = threading.Thread(target=loading_animation, daemon=True)
    thread.start()

    report, error = None, None
    try:
        report = run_research(question)
    except Exception as e:
        error = e
    finally:
        stop_event.set()
        thread.join()
        clear_line()

    if error:
        print(Fore.RED + f"✗ Research failed: {error}")
        return

    path = save_report(question, report)
    print(Fore.GREEN + "✓ Research Completed Successfully!")
    print(Fore.GREEN + f"Your report is saved at: {path}")


if __name__ == "__main__":
    main()