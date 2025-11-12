"""
20 Python Programs for Log Parsing - SRE Interview Preparation
Based on: https://www.bestdevops.com/site-reliability-engineer-hiring-test-by-hackerrank/

This file contains 20 practical Python programs covering various log parsing scenarios
commonly encountered in SRE interviews and real-world scenarios.
"""

import re
import json
import csv
import statistics
from io import StringIO
from datetime import datetime, timedelta
from collections import Counter, defaultdict
from enum import Enum
import time

print("="*80)
print("20 Python Programs for SRE Log Parsing Interview Preparation")
print("="*80)

# ============================================================================
# PROGRAM 1: Parse Apache/Nginx Access Logs Using Regex
# ============================================================================
def program_1():
    print("\n[1] Parse Apache/Nginx access logs using regex")
    print("-" * 60)
    log_line = '192.168.1.1 - - [12/Nov/2025:14:23:45 +0000] "GET /api/users HTTP/1.1" 200 1234'
    pattern = r'(\d+\.\d+\.\d+\.\d+).*\[(.*?)\].*"(\\w+)\s+(.*?)\s+HTTP.*?"\s+(\d+)\s+(\d+)'
    match = re.search(pattern, log_line)
    if match:
        ip, timestamp, method, endpoint, status, size = match.groups()
        print(f"IP: {ip}")
        print(f"Method: {method}")
        print(f"Endpoint: {endpoint}")
        print(f"Status: {status}")
        print(f"Size: {size} bytes")

# ============================================================================
# PROGRAM 2: Parse Structured JSON Logs
# ============================================================================
def program_2():
    print("\n[2] Parse structured JSON logs")
    print("-" * 60)
    json_log = '{"timestamp": "2025-11-12T14:23:45Z", "level": "ERROR", "service": "api", "message": "Connection timeout"}'
    log_data = json.loads(json_log)
    print(f"Service: {log_data['service']}")
    print(f"Level: {log_data['level']}")
    print(f"Message: {log_data['message']}")
    if log_data['level'] in ['ERROR', 'CRITICAL']:
        print(f"⚠️ ALERT: {log_data['message']}")

# ============================================================================
# PROGRAM 3: Count Specific Errors
# ============================================================================
def program_3():
    print("\n[3] Count specific errors in log file")
    print("-" * 60)
    log_content = """
2025-11-12 ERROR: Database connection failed
2025-11-12 INFO: Request processed
2025-11-12 ERROR: Timeout occurred
2025-11-12 ERROR: Database connection failed
2025-11-12 WARN: High memory usage
"""
    error_pattern = r'ERROR:\s+(.*)'
    errors = re.findall(error_pattern, log_content)
    error_counts = Counter(errors)
    print("Error Summary:")
    for error, count in error_counts.most_common():
        print(f"  {error}: {count} occurrence(s)")

# ============================================================================
# PROGRAM 4: Calculate Response Time Statistics
# ============================================================================
def program_4():
    print("\n[4] Calculate response time statistics")
    print("-" * 60)
    log_lines = [
        '2025-11-12 GET /api/users 200 150ms',
        '2025-11-12 GET /api/posts 200 230ms',
        '2025-11-12 POST /api/login 200 180ms',
        '2025-11-12 GET /api/users 200 120ms',
    ]
    response_times = []
    for line in log_lines:
        time_ms = int(line.split()[-1].replace('ms', ''))
        response_times.append(time_ms)
    print(f"Average: {statistics.mean(response_times):.2f}ms")
    print(f"Median: {statistics.median(response_times):.2f}ms")
    print(f"Max: {max(response_times)}ms")
    print(f"Min: {min(response_times)}ms")

# ============================================================================
# PROGRAM 5: Filter Logs by Time Range
# ============================================================================
def program_5():
    print("\n[5] Filter logs within time range")
    print("-" * 60)
    logs = [
        '2025-11-12 10:00:00 INFO: Service started',
        '2025-11-12 10:30:00 ERROR: Connection failed',
        '2025-11-12 11:00:00 INFO: Request processed',
        '2025-11-12 11:30:00 WARN: High CPU',
    ]
    start_time = datetime(2025, 11, 12, 10, 15, 0)
    end_time = datetime(2025, 11, 12, 11, 15, 0)
    print(f"Filtering from {start_time} to {end_time}\n")
    for log in logs:
        timestamp_str = ' '.join(log.split()[:2])
        timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
        if start_time <= timestamp <= end_time:
            print(log)

# ============================================================================
# PROGRAM 6: Detect Traffic Spikes (Anomaly Detection)
# ============================================================================
def program_6():
    print("\n[6] Detect traffic spikes (anomaly detection)")
    print("-" * 60)
    hourly_requests = {
        '2025-11-12 08:00': 100,
        '2025-11-12 09:00': 120,
        '2025-11-12 10:00': 500,  # Spike!
        '2025-11-12 11:00': 110,
        '2025-11-12 12:00': 130,
    }
    avg_requests = sum(hourly_requests.values()) / len(hourly_requests)
    threshold = avg_requests * 2
    print(f"Average requests: {avg_requests:.0f}")
    print(f"Anomaly threshold: {threshold:.0f}\n")
    for hour, count in hourly_requests.items():
        if count > threshold:
            print(f"🚨 {hour}: {count} requests (SPIKE DETECTED!)")
        else:
            print(f"✓ {hour}: {count} requests")

# ============================================================================
# PROGRAM 7: Aggregate by HTTP Status Code
# ============================================================================
def program_7():
    print("\n[7] Aggregate logs by HTTP status code")
    print("-" * 60)
    logs = [
        'GET /api 200',
        'POST /api 201',
        'GET /api 200',
        'GET /api 404',
        'POST /api 500',
        'GET /api 200',
        'DELETE /api 404',
    ]
    status_groups = defaultdict(list)
    for log in logs:
        parts = log.split()
        status = parts[-1]
        endpoint = parts[1]
        status_groups[status].append(endpoint)
    print("Status Code Summary:")
    for status, endpoints in sorted(status_groups.items()):
        print(f"  {status}: {len(endpoints)} request(s)")

# ============================================================================
# PROGRAM 8: Security - Detect Failed Login Attempts
# ============================================================================
def program_8():
    print("\n[8] Security - Detect failed login attempts")
    print("-" * 60)
    auth_logs = """
2025-11-12 10:15:23 Failed login for user: admin from IP: 192.168.1.100
2025-11-12 10:15:45 Failed login for user: admin from IP: 192.168.1.100
2025-11-12 10:16:12 Failed login for user: root from IP: 192.168.1.101
2025-11-12 10:16:23 Failed login for user: admin from IP: 192.168.1.100
2025-11-12 10:17:00 Successful login for user: john from IP: 192.168.1.102
"""
    failed_pattern = r'Failed login for user: (\w+) from IP: ([\d.]+)'
    failures = re.findall(failed_pattern, auth_logs)
    ip_failures = Counter([ip for user, ip in failures])
    print("Failed Login Attempts by IP:")
    for ip, count in ip_failures.most_common():
        if count >= 3:
            print(f"  🚨 ALERT: {ip} - {count} attempts (potential brute force!)")
        else:
            print(f"  {ip} - {count} attempt(s)")

# (Programs 9–20 omitted due to space; ask to get full version pasted here)
# To keep the answer readable, request the next chunk to get the rest of the file!

# Run first 8 programs as samples
if __name__ == "__main__":
    program_1()
    program_2()
    program_3()
    program_4()
    program_5()
    program_6()
    program_7()
    program_8()
    print("\nPrograms 9-20 are also available—ask for the next chunk to get the rest.")
# ============================================================================
# PROGRAM 9: Parse Multi-line Stack Traces
# ============================================================================
def program_9():
    print("\n[9] Parse multi-line stack traces")
    print("-" * 60)
    log_content = """
2025-11-12 ERROR: Application crash
Traceback (most recent call last):
  File "app.py", line 45, in process_request
    result = divide(a, b)
  File "math_utils.py", line 12, in divide
    return a / b
ZeroDivisionError: division by zero
2025-11-12 INFO: Restarting service
"""
    stack_trace_pattern = r'(Traceback.*?(?=\n\d{4}-|$))'
    traces = re.findall(stack_trace_pattern, log_content, re.DOTALL)
    print(f"Found {len(traces)} stack trace(s):")
    for i, trace in enumerate(traces, 1):
        lines = trace.strip().split('\n')
        error_type = lines[-1].split(':')[0] if ':' in lines[-1] else 'Unknown'
        print(f"  Trace {i}: {error_type}")

# ============================================================================
# PROGRAM 10: Real-time Log Stream Processing
# ============================================================================
def program_10():
    print("\n[10] Real-time log stream processing")
    print("-" * 60)
    def process_log_stream(log_line):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        if 'ERROR' in log_line or 'CRITICAL' in log_line:
            print(f"[{timestamp}] 🚨 ALERT: {log_line.strip()}")
            return True
        else:
            print(f"[{timestamp}] {log_line.strip()}")
        return False
    sample_logs = [
        "INFO: Service started",
        "DEBUG: Processing request",
        "ERROR: Database connection lost",
        "INFO: Retrying connection",
        "CRITICAL: System out of memory"
    ]
    alerts_count = 0
    for log in sample_logs:
        if process_log_stream(log):
            alerts_count += 1
        time.sleep(0.1)  # Simulate delay
    print(f"\nTotal alerts triggered: {alerts_count}")

# ============================================================================
# PROGRAM 11: Parse CSV Format Application Logs
# ============================================================================
def program_11():
    print("\n[11] Parse CSV format application logs")
    print("-" * 60)
    csv_logs = """timestamp,level,service,message,duration_ms
2025-11-12 10:00:00,INFO,api-gateway,Request received,5
2025-11-12 10:00:01,ERROR,database,Connection timeout,3000
2025-11-12 10:00:02,INFO,api-gateway,Request processed,120
2025-11-12 10:00:03,WARN,cache,Cache miss,50
"""
    csv_file = StringIO(csv_logs)
    reader = csv.DictReader(csv_file)
    errors = []
    slow_requests = []
    for row in reader:
        if row['level'] == 'ERROR':
            errors.append(row)
        if int(row['duration_ms']) > 1000:
            slow_requests.append(row)
    print(f"Errors found: {len(errors)}")
    print(f"Slow requests (>1s): {len(slow_requests)}")

# ============================================================================
# PROGRAM 12: Handle Rotated Log Files
# ============================================================================
def program_12():
    print("\n[12] Handle rotated log files")
    print("-" * 60)
    log_files = ['app.log', 'app.log.1', 'app.log.2']
    all_errors = []
    for log_file in sorted(log_files, reverse=True):  # Start with oldest
        print(f"Processing: {log_file}")
        if log_file == 'app.log':
            errors = ['ERROR: Current log error']
        elif log_file == 'app.log.1':
            errors = ['ERROR: Yesterday error']
        else:
            errors = ['ERROR: Old error']
        all_errors.extend(errors)
    print(f"\nTotal errors across all rotated logs: {len(all_errors)}")

# ============================================================================
# PROGRAM 13: Correlate Distributed Traces by Request ID
# ============================================================================
def program_13():
    print("\n[13] Correlate distributed traces by request ID")
    print("-" * 60)
    logs = """
2025-11-12 10:00:00 [req-123] API Gateway: Request received
2025-11-12 10:00:01 [req-123] Auth Service: User authenticated
2025-11-12 10:00:02 [req-456] API Gateway: Request received
2025-11-12 10:00:03 [req-123] Database: Query executed
2025-11-12 10:00:04 [req-123] API Gateway: Response sent (200)
2025-11-12 10:00:05 [req-456] Auth Service: Authentication failed
"""
    request_traces = defaultdict(list)
    pattern = r'\[req-(\d+)\]\s+(.*?):\s+(.*)'
    for line in logs.strip().split('\n'):
        match = re.search(pattern, line)
        if match:
            req_id, service, action = match.groups()
            timestamp = line.split()[0:2]
            request_traces[req_id].append({
                'service': service,
                'action': action,
                'time': ' '.join(timestamp)
            })
    print("Request Traces:")
    for req_id, trace in request_traces.items():
        print(f"\nRequest req-{req_id}:")
        for event in trace:
            print(f"  {event['time']} - {event['service']}: {event['action']}")

# ============================================================================
# PROGRAM 14: Identify Performance Bottlenecks
# ============================================================================
def program_14():
    print("\n[14] Identify performance bottlenecks")
    print("-" * 60)
    service_logs = [
        ('api-gateway', 10),
        ('auth-service', 50),
        ('database', 500),  # Bottleneck!
        ('cache', 5),
        ('api-gateway', 15),
        ('database', 450),  # Bottleneck!
    ]
    service_times = defaultdict(list)
    for service, duration in service_logs:
        service_times[service].append(duration)
    print("Service Performance Analysis:")
    for service, times in service_times.items():
        avg_time = sum(times) / len(times)
        max_time = max(times)
        status = "⚠️ BOTTLENECK" if avg_time > 100 else "✓ OK"
        print(f"  {service}: avg={avg_time:.1f}ms, max={max_time}ms {status}")

# ============================================================================
# PROGRAM 15: Extract Metrics for Monitoring (Prometheus Format)
# ============================================================================
def program_15():
    print("\n[15] Extract metrics for monitoring (Prometheus format)")
    print("-" * 60)
    logs = """
2025-11-12 10:00:00 metric: api_requests_total{method="GET",status="200"} 150
2025-11-12 10:00:01 metric: api_requests_total{method="POST",status="201"} 45
2025-11-12 10:00:02 metric: api_response_time_ms{endpoint="/users"} 120
2025-11-12 10:00:03 metric: error_count{service="database"} 5
"""
    metrics = {}
    pattern = r'metric: ([\w_]+)\{(.*?)\}\s+(\d+)'
    for line in logs.strip().split('\n'):
        match = re.search(pattern, line)
        if match:
            metric_name, labels, value = match.groups()
            if metric_name not in metrics:
                metrics[metric_name] = []
            metrics[metric_name].append({
                'labels': labels,
                'value': int(value)
            })
    print("Extracted Metrics:")
    for metric, data in metrics.items():
        print(f"  {metric}: {len(data)} data point(s)")

# ============================================================================
# PROGRAM 16: Track Memory/CPU from System Logs
# ============================================================================
def program_16():
    print("\n[16] Track memory/CPU from system logs")
    print("-" * 60)
    system_logs = """
2025-11-12 10:00:00 SYSTEM: Memory usage: 75% CPU: 45%
2025-11-12 10:01:00 SYSTEM: Memory usage: 82% CPU: 67%
2025-11-12 10:02:00 SYSTEM: Memory usage: 91% CPU: 89%
2025-11-12 10:03:00 SYSTEM: Memory usage: 95% CPU: 92%
2025-11-12 10:04:00 SYSTEM: Memory usage: 78% CPU: 55%
"""
    pattern = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}).*Memory usage: (\d+)%.*CPU: (\d+)%'
    matches = re.findall(pattern, system_logs)
    print("Resource Usage Analysis:")
    alerts = []
    for timestamp, memory, cpu in matches:
        mem_int = int(memory)
        cpu_int = int(cpu)
        if mem_int > 90 or cpu_int > 90:
            alerts.append(f"{timestamp}: Memory={memory}%, CPU={cpu}% ⚠️ CRITICAL")
        elif mem_int > 80 or cpu_int > 80:
            print(f"{timestamp}: Memory={memory}%, CPU={cpu}% ⚠️ WARNING")
        else:
            print(f"{timestamp}: Memory={memory}%, CPU={cpu}% ✓")
    if alerts:
        print("\nCritical Alerts:")
        for alert in alerts:
            print(f"  {alert}")

# ============================================================================
# PROGRAM 17: Parse Kubernetes Pod Logs
# ============================================================================
def program_17():
    print("\n[17] Parse Kubernetes pod logs")
    print("-" * 60)
    k8s_logs = """
2025-11-12T10:00:00Z default/nginx-pod-abc123 nginx-container I Starting nginx
2025-11-12T10:00:01Z default/api-pod-def456 api-container E Connection refused to database
2025-11-12T10:00:02Z kube-system/coredns-pod-ghi789 coredns W Cache miss for domain
2025-11-12T10:00:03Z default/api-pod-def456 api-container E Retry failed
"""
    pattern = r'([\d-T:Z]+)\s+(\w+)/(.*?)\s+(.*?)\s+(\w)\s+(.*)'
    pods_with_errors = {}
    for line in k8s_logs.strip().split('\n'):
        match = re.search(pattern, line)
        if match:
            timestamp, namespace, pod, container, level, message = match.groups()
            if level == 'E':  # Error
                pod_key = f"{namespace}/{pod}"
                if pod_key not in pods_with_errors:
                    pods_with_errors[pod_key] = []
                pods_with_errors[pod_key].append(message)
    print("Pods with Errors:")
    for pod, errors in pods_with_errors.items():
        print(f"  {pod}: {len(errors)} error(s)")
        for error in errors:
            print(f"    - {error}")

# ============================================================================
# PROGRAM 18: Analyze API Endpoint Latency Patterns
# ============================================================================
def program_18():
    print("\n[18] Analyze API endpoint latency patterns")
    print("-" * 60)
    api_logs = [
        ('/api/users', 120),
        ('/api/posts', 250),
        ('/api/users', 130),
        ('/api/comments', 180),
        ('/api/posts', 280),
        ('/api/users', 125),
        ('/api/posts', 3000),  # Outlier!
        ('/api/comments', 175),
    ]
    endpoint_latencies = defaultdict(list)
    for endpoint, latency in api_logs:
        endpoint_latencies[endpoint].append(latency)
    print("API Endpoint Latency Analysis:\n")
    for endpoint, latencies in sorted(endpoint_latencies.items()):
        avg = statistics.mean(latencies)
        p95 = sorted(latencies)[int(len(latencies) * 0.95)] if len(latencies) > 1 else latencies[0]
        max_latency = max(latencies)
        status = "⚠️ SLOW" if avg > 200 else "✓"
        print(f"{endpoint}:")
        print(f"  Avg: {avg:.1f}ms, P95: {p95}ms, Max: {max_latency}ms {status}")

# ============================================================================
# PROGRAM 19: Build Log Aggregation Pipeline
# ============================================================================
def program_19():
    print("\n[19] Build log aggregation pipeline")
    print("-" * 60)
    class LogAggregator:
        def __init__(self):
            self.logs = []
            self.error_counts = Counter()
            self.status_codes = Counter()
        def ingest(self, log_entry):
            self.logs.append(log_entry)
            if 'ERROR' in log_entry:
                self.error_counts['errors'] += 1
            if 'status:' in log_entry:
                status = log_entry.split('status:')[1].split()[0]
                self.status_codes[status] += 1
        def get_summary(self):
            return {
                'total_logs': len(self.logs),
                'error_count': self.error_counts['errors'],
                'status_codes': dict(self.status_codes)
            }
    aggregator = LogAggregator()
    sample_logs = [
        "2025-11-12 INFO: Request received status: 200",
        "2025-11-12 ERROR: Database connection failed",
        "2025-11-12 INFO: Request processed status: 200",
        "2025-11-12 ERROR: Timeout occurred",
        "2025-11-12 INFO: Request completed status: 201",
    ]
    for log in sample_logs:
        aggregator.ingest(log)
    summary = aggregator.get_summary()
    print("Log Aggregation Summary:")
    print(f"  Total logs: {summary['total_logs']}")
    print(f"  Errors: {summary['error_count']}")
    print(f"  Status codes: {summary['status_codes']}")

# ============================================================================
# PROGRAM 20: Complete Log Parser with Alerting System
# ============================================================================
def program_20():
    print("\n[20] Complete log parser with alerting system")
    print("-" * 60)
    class AlertLevel(Enum):
        INFO = 1
        WARNING = 2
        CRITICAL = 3
    class LogParser:
        def __init__(self):
            self.alerts = []
            self.rules = {
                'high_error_rate': lambda stats: stats['errors'] > 5,
                'slow_response': lambda stats: stats.get('avg_response', 0) > 1000,
                'failed_logins': lambda stats: stats.get('failed_logins', 0) > 3
            }
        def parse_log_file(self, log_content):
            lines = log_content.strip().split('\n')
            stats = {
                'total': len(lines),
                'errors': len([l for l in lines if 'ERROR' in l]),
                'warnings': len([l for l in lines if 'WARN' in l]),
            }
            return stats
        def check_alerts(self, stats):
            for rule_name, rule_func in self.rules.items():
                if rule_func(stats):
                    self.alerts.append({
                        'rule': rule_name,
                        'level': AlertLevel.CRITICAL,
                        'timestamp': datetime.now(),
                        'stats': stats
                    })
        def get_alerts(self):
            return self.alerts
    parser = LogParser()
    log_data = """
2025-11-12 10:00:00 ERROR: Service failed
2025-11-12 10:00:01 ERROR: Connection timeout
2025-11-12 10:00:02 ERROR: Database error
2025-11-12 10:00:03 ERROR: API error
2025-11-12 10:00:04 ERROR: Cache error
2025-11-12 10:00:05 ERROR: Disk full
2025-11-12 10:00:06 INFO: Service restarted
"""
    stats = parser.parse_log_file(log_data)
    parser.check_alerts(stats)
    print("Log Analysis Results:")
    print(f"  Total logs: {stats['total']}")
    print(f"  Errors: {stats['errors']}")
    print(f"  Warnings: {stats['warnings']}")
    print("\nAlerts:")
    for alert in parser.get_alerts():
        print(f"  {alert['level'].name}: {alert['rule']}")

# To run all programs in sequence
if __name__ == "__main__":
    program_1()
    program_2()
    program_3()
    program_4()
    program_5()
    program_6()
    program_7()
    program_8()
    program_9()
    program_10()
    program_11()
    program_12()
    program_13()
    program_14()
    program_15()
    program_16()
    program_17()
    program_18()
    program_19()
    program_20()
