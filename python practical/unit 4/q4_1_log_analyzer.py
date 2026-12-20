# Unit: 4
# Question Number: 4.1

import datetime
import os
import re
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

SAMPLE_LINES = [
    "2026-12-01 08:00:01 INFO Server started on port 8080",
    "2026-12-01 08:00:05 INFO Database connection established",
    "2026-12-01 08:01:12 INFO User login successful for user admin",
    "2026-12-01 08:03:45 WARNING High memory usage detected on server",
    "2026-12-01 08:05:30 INFO Request processed successfully",
    "2026-12-01 08:07:02 ERROR Database connection timeout",
    "2026-12-01 08:07:10 INFO Retrying database connection",
    "2026-12-01 08:07:15 INFO Database connection established",
    "2026-12-01 08:10:44 WARNING Slow response from payment service",
    "2026-12-01 08:12:09 INFO User login successful for user guest",
    "2026-12-01 08:15:21 ERROR Payment service unavailable",
    "2026-12-01 08:16:00 INFO Request processed successfully",
    "2026-12-01 08:18:33 WARNING Disk space low on server",
    "2026-12-01 08:20:47 INFO User logout successful for user guest",
    "2026-12-01 08:22:15 ERROR Failed to write cache file",
    "2026-12-01 08:25:00 INFO Cache cleared successfully",
    "2026-12-01 08:27:41 INFO Request processed successfully",
    "2026-12-01 08:30:12 WARNING High memory usage detected on server",
    "2026-12-01 08:33:58 INFO Backup job started",
    "2026-12-01 08:40:03 INFO Backup job completed successfully",
    "2026-12-01 08:45:19 ERROR Unhandled exception in request handler",
    "2026-12-01 08:50:00 INFO Server health check passed",
]


def generate_log():
    with open(LOG, "w") as f:
        for line in SAMPLE_LINES:
            f.write(line + "\n")
    with open(LOG, "a") as f:
        f.write("2026-12-01 08:55:00 INFO Scheduled maintenance window opened\n")
        f.write("2026-12-01 09:00:00 INFO Scheduled maintenance window closed\n")


def analyze():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(LOG, "r") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())
            parts = line.split()
            if len(parts) >= 3 and parts[2] in ("INFO", "WARNING", "ERROR"):
                levels[parts[2]] += 1
                message = " ".join(parts[3:])
                for w in re.findall(r"[A-Za-z]+", message.lower()):
                    words[w] += 1
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(stats):
    lines, words, chars, levels, top = stats
    with open(REPORT, "w") as f:
        f.write("=" * 40 + "\n")
        f.write("        SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (w, c) in enumerate(top, 1):
            f.write(f"  {rank}. {w:<15} {c}\n")


def append_audit():
    with open(AUDIT, "a") as f:
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{stamp}] log analysis executed\n")


def main():
    generate_log()
    stats = analyze()
    write_report(stats)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files created: server.log, report.txt, audit.txt (appended)")


if __name__ == "__main__":
    main()
