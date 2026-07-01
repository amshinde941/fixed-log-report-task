import json
import re
from collections import Counter

paths, ips, total = Counter(), set(), 0

with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        # FIXED: Added opening parenthesis after r"
        m = re.search(r"(GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ", line)
        if m:
            paths[m.group(2)] += 1

with open("/app/report.json", "w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0] if paths else "",
        },
        out,
    )