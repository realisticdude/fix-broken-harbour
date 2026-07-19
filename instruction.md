There's an Apache-style access log at /app/access.log. Parse it and write a summary report to /app/report.json as a JSON object with exactly these three keys:



\- "total\_requests": the total number of log lines.

\- "unique\_ips": the count of distinct client IP addresses that appear in the log.

\- "top\_path": the single most frequently requested path (the path portion of the request line, not including the HTTP method or protocol version). If there's a tie, any of the tied paths is acceptable.



A correct run satisfies all of the following:



1\. /app/report.json exists and contains valid JSON.

2\. "total\_requests" equals the number of non-empty lines in /app/access.log.

3\. "unique\_ips" equals the number of distinct client IP addresses across all log lines.

4\. "top\_path" equals the path requested more often than any other path in the log.

