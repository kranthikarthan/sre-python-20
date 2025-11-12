# SRE Interview Preparation: 20 Python Log Parsing Programs
## Complete Study Guide

Based on: https://www.bestdevops.com/site-reliability-engineer-hiring-test-by-hackerrank/

---

## Overview

This guide contains 20 Python programs covering essential log parsing skills for SRE interviews.  
These programs are based on real-world scenarios and common interview questions at companies like  
FAANG, startups, and enterprise organizations.

### Key Skills Covered:
- Regular expressions and pattern matching
- Statistical analysis and anomaly detection
- Security monitoring and threat detection
- Performance analysis and bottleneck identification
- Distributed system tracing
- Real-time stream processing
- Production alerting systems

---

## Programs by Category

### 1. Basic Parsing & Regex (Programs 1, 9)
**Program 1: Parse Apache/Nginx Access Logs**  
- **Key Concepts**: regex patterns, group extraction, log format understanding  
- **Interview Focus**: Can you parse standard log formats?  
- **Libraries**: `re`

**Program 9: Parse Multi-line Stack Traces**  
- **Key Concepts**: multi-line regex, DOTALL flag, error identification  
- **Interview Focus**: Can you handle complex log structures?  
- **Libraries**: `re`

### 2. Structured Logs (Programs 2, 11)
**Program 2: Parse JSON Logs**  
- **Key Concepts**: JSON parsing, structured data, filtering by severity  
- **Interview Focus**: Modern logging standards  
- **Libraries**: `json`

**Program 11: Parse CSV Logs**  
- **Key Concepts**: CSV parsing, dictionary reader, structured iteration  
- **Interview Focus**: Different log formats  
- **Libraries**: `csv`, `io`

### 3. Analysis & Statistics (Programs 3, 4, 14, 18)
**Program 3: Count Specific Errors**  
- **Key Concepts**: Counter, frequency analysis, most_common  
- **Interview Focus**: Can you aggregate and summarize?  
- **Libraries**: `collections.Counter`, `re`

**Program 4: Response Time Statistics**  
- **Key Concepts**: mean, median, min, max, percentiles  
- **Interview Focus**: Performance metrics calculation  
- **Libraries**: `statistics`

**Program 14: Identify Performance Bottlenecks**  
- **Key Concepts**: Service latency aggregation, threshold detection  
- **Interview Focus**: Production troubleshooting  
- **Real-world Application**: Finding slow services in microservices

**Program 18: API Endpoint Latency Analysis**  
- **Key Concepts**: P95/P99 percentiles, latency distribution  
- **Interview Focus**: SLO/SLA monitoring  
- **Real-world Application**: API performance tracking

### 4. Time-based Operations (Programs 5, 16)
**Program 5: Filter Logs by Time Range**  
- **Key Concepts**: datetime parsing, time range filtering  
- **Interview Focus**: Debugging specific time windows  
- **Libraries**: `datetime`

**Program 16: Track Memory/CPU from System Logs**  
- **Key Concepts**: Resource monitoring, threshold alerting  
- **Interview Focus**: System health monitoring  
- **Real-world Application**: Capacity planning

### 5. Anomaly Detection (Program 6)
**Program 6: Detect Traffic Spikes**  
- **Key Concepts**: Statistical threshold, deviation detection  
- **Interview Focus**: Can you identify abnormal patterns?  
- **Real-world Application**: DDoS detection, traffic analysis

### 6. Aggregation (Program 7)
**Program 7: Aggregate by Status Code**  
- **Key Concepts**: defaultdict, grouping, categorization  
- **Interview Focus**: Data organization  
- **Libraries**: `collections.defaultdict`

### 7. Security (Program 8)
**Program 8: Detect Failed Login Attempts**  
- **Key Concepts**: Security monitoring, brute force detection  
- **Interview Focus**: Security awareness  
- **Real-world Application**: Intrusion detection  
- **Threshold**: 3+ failed attempts = alert

### 8. Streaming & Real-time (Program 10)
**Program 10: Real-time Log Processing**  
- **Key Concepts**: Stream processing, event-driven alerting  
- **Interview Focus**: Production monitoring systems  
- **Real-world Application**: Live dashboards, real-time alerts

### 9. File Handling (Program 12)
**Program 12: Handle Rotated Log Files**  
- **Key Concepts**: Multiple file processing, log rotation patterns  
- **Interview Focus**: Production log management  
- **Real-world Application**: Analyzing historical logs

### 10. Distributed Systems (Program 13)
**Program 13: Correlate Distributed Traces**  
- **Key Concepts**: Request ID tracking, distributed tracing  
- **Interview Focus**: Microservices debugging  
- **Real-world Application**: End-to-end request tracking  
- **Tools**: Similar to Jaeger, Zipkin

### 11. Monitoring & Metrics (Program 15)
**Program 15: Extract Metrics (Prometheus Format)**  
- **Key Concepts**: Metric extraction, time-series data  
- **Interview Focus**: Observability  
- **Real-world Application**: Prometheus, Datadog integration

### 12. Kubernetes & Containers (Program 17)
**Program 17: Parse Kubernetes Pod Logs**  
- **Key Concepts**: K8s log format, namespace/pod/container structure  
- **Interview Focus**: Cloud-native systems  
- **Real-world Application**: kubectl logs analysis

### 13. Production Systems (Programs 19, 20)
**Program 19: Log Aggregation Pipeline**  
- **Key Concepts**: Pipeline design, OOP, data flow  
- **Interview Focus**: System architecture  
- **Real-world Application**: ELK stack, Splunk alternatives

**Program 20: Complete Parser with Alerting**  
- **Key Concepts**: Alert rules, production-ready code, enums  
- **Interview Focus**: Production readiness  
- **Real-world Application**: On-call alerting systems

---

## Interview Preparation Tips

### 1. **Time Complexity Matters**
   - Most log parsing should be O(n) or O(n log n)
   - Avoid O(n²) solutions unless necessary
   - Know when to use Counter vs manual counting

### 2. **Memory Efficiency**
   - For large files, use streaming/generators
   - Don't load entire log file into memory
   - Use yield for line-by-line processing

### 3. **Error Handling**
   - Always handle malformed logs gracefully
   - Use try-except for parsing operations
   - Log errors without crashing

### 4. **Regex Best Practices**
   - Use raw strings: r'pattern'
   - Compile patterns for repeated use
   - Use non-greedy matching: .*?
   - Test patterns with regex101.com

### 5. **Common Interview Questions**
   - "Parse this log and find errors" → Program 3
   - "Detect anomalies" → Program 6
   - "Find slow endpoints" → Program 18
   - "Security analysis" → Program 8
   - "Real-time monitoring" → Program 10

### 6. **Data Structures to Know**
   - **Counter**: Frequency counting
   - **defaultdict**: Grouping/aggregation
   - **deque**: Fixed-size buffers
   - **heapq**: Top-k problems (e.g., slowest requests)

### 7. **Libraries to Master**
   - **re**: Regular expressions
   - **collections**: Counter, defaultdict, deque
   - **datetime**: Time parsing and filtering
   - **statistics**: Basic stats (mean, median, stdev)
   - **json/csv**: Structured formats

---

## Practice Strategy

### Week 1: Basics (Programs 1-7)
- Master regex patterns
- Learn Counter and defaultdict
- Practice time parsing

### Week 2: Advanced (Programs 8-14)
- Security monitoring
- Multi-line parsing
- Performance analysis

### Week 3: Production (Programs 15-20)
- Real-time processing
- Distributed systems
- Alert systems

### Mock Interview Questions

1. **Easy**: "Parse access logs and count requests per endpoint"
   → Use Programs 1 + 7

2. **Medium**: "Find API endpoints with P95 latency > 500ms"
   → Use Program 18

3. **Hard**: "Build a real-time alerting system for failed logins"
   → Combine Programs 8 + 10 + 20

---

## HackerRank Specific Tips

Based on actual experiences from the website:

1. **Round 1: HackerRank Test**
   - Time-bound (usually 90 minutes)
   - 2-3 problems
   - Mix of data structures + log parsing
   - Practice on HackerRank beforehand

2. **Common Problem Types**:
   - Parse logs and generate reports
   - Find anomalies/patterns
   - Implement LRU cache (Program 20 concepts)
   - Real-time stream processing

3. **Scoring Criteria**:
   - Correctness (all test cases pass)
   - Time complexity
   - Code quality and readability
   - Edge case handling

---

## Additional Resources

### Online Practice
- HackerRank Interview Preparation Kit
- LeetCode String/Regex problems
- Exercism.io Python track

### Books
- "Site Reliability Engineering" by Google
- "Cracking the Coding Interview" (Chapter 16)

### Tools
- regex101.com for testing patterns
- Python REPL for quick tests
- Jupyter notebooks for exploration

---

## Quick Reference: Key Patterns

Parse timestamp
datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')

Count occurrences
Counter(items).most_common(n)

Group by key
defaultdict(list)
groups[key].append(value)

Extract with regex
re.findall(pattern, text)
re.search(pattern, text).groups()

Filter by condition
[x for x in items if condition(x)]

Calculate percentile
sorted(values)[int(len(values) * 0.95)]

Stream processing
for line in file:
process(line)


---

## Conclusion

These 20 programs cover the essential log parsing scenarios you'll encounter in SRE interviews.  
Practice each one, understand the concepts, and you'll be well-prepared for any log parsing challenge in your interview!

**Good luck! 🚀**
