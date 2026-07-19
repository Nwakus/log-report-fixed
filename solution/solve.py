import json
import re
from collections import Counter

LOG_PATH = "/app/access.log"
REPORT_PATH = "/app/report.json"

method_path_pattern = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+')

paths = Counter()
statuses = Counter()
ips = set()
total = 0

with open(LOG_PATH, encoding="utf-8") as log_file:
    for raw_line in log_file:
        line = raw_line.strip()
        if not line:
            continue

        total += 1
        parts = line.split()
        ips.add(parts[0])
        if len(parts) > 8:
            statuses[parts[8]] += 1

        match = method_path_pattern.search(line)
        if match:
            paths[match.group(1)] += 1

if paths:
    max_count = max(paths.values())
    top_path = sorted(path for path, count in paths.items() if count == max_count)[0]
else:
    top_path = ""

report = {
    "total_requests": total,
    "unique_ips": len(ips),
    "path_counts": dict(sorted(paths.items())),
    "status_counts": dict(sorted(statuses.items())),
    "top_path": top_path,
}

with open(REPORT_PATH, "w", encoding="utf-8") as report_file:
    json.dump(report, report_file, indent=2, sort_keys=True)
    report_file.write("\n")

print(f"wrote {REPORT_PATH}")
