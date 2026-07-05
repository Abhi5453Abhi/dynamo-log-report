An Apache-style access log is waiting for you at /app/access.log. Read it and produce a
small summary of the traffic, then write that summary as JSON to /app/report.json.

The report must be a single JSON object with exactly these three fields:

- total_requests: the total number of requests (log lines) in the file
- unique_ips: the number of distinct client IP addresses (the first field on each line)
- top_path: the request path that was requested most often

Success criteria:

1. A JSON object is written to /app/report.json with the fields total_requests, unique_ips, and top_path.
2. total_requests equals the total number of requests in the log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the path that appears most frequently in the log.
