Analyze the Apache-style access log at /app/access.log and write a JSON summary report to /app/report.json.

Your report must be a JSON object with exactly these keys:
1. "total_requests": the number of non-empty log lines in /app/access.log.
2. "unique_ips": the number of distinct client IP addresses.
3. "path_counts": an object mapping each requested path to its request count.
4. "status_counts": an object mapping each HTTP status code string to its count.
5. "top_path": the requested path with the highest count. If there is a tie, choose the lexicographically smallest tied path.

Do not modify /app/access.log. Use absolute /app paths for all inputs and outputs.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
