# Task: Access Log Analysis

You have an Apache-style access log at `/app/access.log`. Analyze the traffic and produce a JSON summary report.

## Input

The file `/app/access.log` contains Apache combined log format entries. Each line represents one HTTP request with:
- Client IP address
- Timestamp
- HTTP method and requested path
- Status code
- Response size

Example line: