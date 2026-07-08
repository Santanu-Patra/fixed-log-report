# Log Report Task

An Apache-style access log is available at `/app/access.log`.

Your task is to analyze the log and write a JSON report to:

`/app/report.json`

The report **must** be valid JSON and contain **exactly** these three fields:

- `total_requests` (integer): the number of non-empty log entries.
- `unique_ips` (integer): the number of distinct client IP addresses found in the log.
- `top_path` (string): the request path that appears most frequently in the log.

## Success Criteria

1. A file named `/app/report.json` is created.
2. The file contains a valid JSON object with **exactly** these keys:
   - `total_requests`
   - `unique_ips`
   - `top_path`
3. `total_requests` equals the number of non-empty log entries.
4. `unique_ips` equals the number of distinct client IP addresses in the log.
5. `top_path` equals the most frequently requested path in the log.
