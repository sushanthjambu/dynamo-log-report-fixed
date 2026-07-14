Analyze the Apache-style access log at /app/access.log and write the resulting JSON
report to /app/report.json.

1. The report must be a valid JSON object containing exactly the keys
   total_requests, unique_ips, and top_path.
2. total_requests must be the number of nonempty requests in the access log.
3. unique_ips must be the number of distinct client IP addresses in the access log.
4. top_path must be the URL path requested most frequently in the access log.

You have 120 seconds to complete this task.
