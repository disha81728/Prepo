"""
questions_core.py - Core CS (DBMS, OS, CN), SQL, Python Internals, OOP & LLD (35 questions)
Every question includes concept_background, 3 progressive hints, solution_code/explanation,
companies, and pattern tags.
"""

from __future__ import annotations
from typing import Any, Dict, List

CORE_CS_QUESTIONS: List[Dict[str, Any]] = [
    # =========================================================================
    # CORE CS — DBMS (4 questions)
    # =========================================================================
    {
        "id": "dbms_001",
        "title": "ACID Properties in Databases",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["Amazon", "TCS", "Infosys", "Oracle"],
        "concept_background": (
            "Transactions bundle multiple DB operations into one logical unit of work. "
            "ACID guarantees ensure concurrent users and system crashes never leave business data half-updated or corrupted."
        ),
        "description": (
            "Explain the ACID properties in databases. What does each letter stand for, "
            "why is it critical for transaction management, and give a banking transfer example."
        ),
        "expected_keywords": ["Atomicity", "Consistency", "Isolation", "Durability", "rollback", "commit", "transaction"],
        "hints": [
            "Think about transferring Rs 500 from Account A to Account B—what can fail mid-way?",
            "Cover all 4: Atomicity (all-or-nothing), Consistency (valid state), Isolation (concurrent safety), Durability (persisted after crash).",
            "Mention Write-Ahead Logging (WAL) / undo-redo logs for Atomicity & Durability and locks/MVCC for Isolation."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Atomicity:** All-or-nothing. If debit succeeds and credit crashes, rollback restores Account A.\n"
            "- **Consistency:** Constraints, triggers, and invariants (e.g., total balance conserved, non-negative balance) remain valid before and after.\n"
            "- **Isolation:** Concurrent transfers don't cause dirty reads or lost updates (handled via locks/MVCC).\n"
            "- **Durability:** Once committed, changes survive power failures via Write-Ahead Logs (WAL) flushed to disk."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Transaction Guarantees",
        "tags": ["acid", "transactions", "dbms"],
        "xp_reward": 50,
    },
    {
        "id": "dbms_002",
        "title": "Database Normalization (1NF to BCNF)",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Microsoft", "Oracle", "Infosys", "Wipro"],
        "concept_background": (
            "Normalization decomposes tables to eliminate redundant storage and insert/update/delete anomalies. "
            "In read-heavy analytics, engineers sometimes selectively denormalize to avoid expensive multi-table joins."
        ),
        "description": (
            "Explain 1NF, 2NF, 3NF, and BCNF with concise examples. "
            "What anomalies does normalization solve, and when would you intentionally denormalize?"
        ),
        "expected_keywords": ["1NF", "2NF", "3NF", "BCNF", "atomic", "partial dependency", "transitive dependency", "redundancy", "join"],
        "hints": [
            "Each normal form removes one specific kind of redundancy or dependency.",
            "1NF = atomic values; 2NF = no partial dependency; 3NF = no transitive dependency; BCNF = every determinant is a superkey.",
            "Mention update/insert/delete anomalies solved, and denormalization trade-off (faster reads vs extra storage/sync risk)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **1NF:** Atomic columns, no repeating groups/lists.\n"
            "- **2NF:** 1NF + no non-prime attribute partially depends on part of a composite key.\n"
            "- **3NF:** 2NF + no transitive dependency (non-key -> non-key).\n"
            "- **BCNF:** For every functional dependency X -> Y, X must be a superkey.\n"
            "- **Denormalization:** Used when read speed (fewer JOINs) outweighs extra write complexity."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Schema Design",
        "tags": ["normalization", "dbms", "schema-design"],
        "xp_reward": 100,
    },
    {
        "id": "dbms_003",
        "title": "B+ Tree vs Hash Index for Range Queries",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Amazon", "Oracle", "Flipkart"],
        "concept_background": (
            "Hash indexes map keys to random buckets in O(1) but destroy sorted order. "
            "B+ Trees store sorted keys with doubly-linked leaf nodes, enabling fast logarithmic seeks plus sequential range scans."
        ),
        "description": "Which index structure is far better for `SELECT * FROM orders WHERE amount BETWEEN 1000 AND 5000`?",
        "options": [
            "A) Hash Index — O(1) lookup",
            "B) B+ Tree Index — supports ordered leaf traversal",
            "C) Unindexed Heap Scan",
            "D) Both B+ Tree and Hash Index perform identically",
        ],
        "correct_option": "B) B+ Tree Index — supports ordered leaf traversal",
        "hints": [
            "Think about how a hash function scatters consecutive numbers 1001 and 1002.",
            "Hash indexes only support equality (=), not inequalities (<, >, BETWEEN).",
            "B+ Trees link leaf pages sequentially, making range scans a single O(log n) seek plus leaf walk."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**B) B+ Tree Index** is optimal because keys are kept sorted and leaf nodes form a linked list. "
            "Hash indexes scatter keys into buckets, so `BETWEEN` requires checking every bucket or falling back to a full table scan."
        ),
        "time_complexity": "O(log n + k)",
        "space_complexity": "O(n)",
        "pattern": "Database Indexing",
        "tags": ["indexing", "b-tree", "dbms"],
        "xp_reward": 50,
    },
    {
        "id": "dbms_004",
        "title": "Deadlocks & Coffman Conditions",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Microsoft", "Cisco"],
        "concept_background": (
            "A deadlock occurs when concurrent transactions or threads wait forever for resources held by each other in a cycle. "
            "Breaking any single Coffman condition prevents deadlock."
        ),
        "description": "What is a deadlock? State the 4 Coffman conditions required for a deadlock and explain two ways systems prevent or recover from it.",
        "expected_keywords": ["mutual exclusion", "hold and wait", "no preemption", "circular wait", "wait-for graph", "timeout", "lock ordering"],
        "hints": [
            "Think of Transaction 1 holding Lock A waiting for B, while Transaction 2 holds Lock B waiting for A.",
            "List the 4 Coffman conditions: Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait.",
            "Prevention: consistent lock ordering breaks Circular Wait. Detection: wait-for graph cycle detection + victim rollback."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**4 Coffman Conditions (all must hold):**\n"
            "1. **Mutual Exclusion** (resource isn't shareable)\n"
            "2. **Hold and Wait** (holds one lock while requesting another)\n"
            "3. **No Preemption** (locks can't be forcibly taken)\n"
            "4. **Circular Wait** (cycle in wait-for chain)\n\n"
            "**Handling:** Impose global lock acquisition order (prevents Circular Wait), or run cycle detection on wait-for graph and abort the younger victim transaction."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Concurrency Control",
        "tags": ["deadlock", "dbms", "os"],
        "xp_reward": 100,
    },

    # =========================================================================
    # CORE CS — Operating Systems (4 questions)
    # =========================================================================
    {
        "id": "os_001",
        "title": "Process vs Thread & Context Switching",
        "category": "Core CS",
        "sub_category": "OS",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["Amazon", "Microsoft", "Qualcomm", "TCS"],
        "concept_background": (
            "A process is an isolated execution environment with its own virtual address space. "
            "Threads are lightweight execution units inside a process sharing code, heap, and open files, while keeping private stacks and registers."
        ),
        "description": "Compare Processes and Threads. What memory/resources do threads share vs keep private, and why is thread context switching cheaper?",
        "expected_keywords": ["address space", "heap", "stack", "registers", "TLB", "PCB", "TCB", "shared memory"],
        "hints": [
            "Compare isolation vs lightweight communication.",
            "Mention shared heap/code/data/files vs private stack, program counter, and registers.",
            "Thread context switch avoids flushing page tables / TLB because the virtual address space stays identical."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Shared across threads:** Code, global data, heap memory, open file descriptors.\n"
            "- **Private per thread:** Call stack, CPU registers, Program Counter (PC), Thread Control Block.\n"
            "- **Why cheaper:** Switching processes requires switching page tables and invalidating TLB caches; switching threads stays inside the same address space."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "OS Concurrency",
        "tags": ["process", "thread", "os"],
        "xp_reward": 50,
    },
    {
        "id": "os_002",
        "title": "CPU Scheduling: Non-Preemptive Algorithm",
        "category": "Core CS",
        "sub_category": "OS",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Wipro"],
        "concept_background": (
            "Non-preemptive scheduling lets a running process hold the CPU until it finishes or blocks for I/O. "
            "Preemptive scheduling interrupts processes via timer ticks (e.g., Round Robin time quantum)."
        ),
        "description": "Which of the following CPU scheduling algorithms is strictly non-preemptive by definition?",
        "options": [
            "A) Round Robin (RR)",
            "B) Shortest Remaining Time First (SRTF)",
            "C) First Come First Serve (FCFS)",
            "D) Preemptive Priority Scheduling",
        ],
        "correct_option": "C) First Come First Serve (FCFS)",
        "hints": [
            "Round Robin uses a time slice/quantum to preempt.",
            "SRTF preempts whenever a shorter job arrives.",
            "FCFS runs jobs strictly in arrival order to completion (suffers from Convoy Effect)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**C) FCFS** is strictly non-preemptive: once a job gets the CPU, it executes until completion or blocking I/O. "
            "Its main drawback is the **Convoy Effect**, where short jobs wait behind one long CPU-bound job."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "CPU Scheduling",
        "tags": ["cpu-scheduling", "os"],
        "xp_reward": 50,
    },
    {
        "id": "os_003",
        "title": "Virtual Memory, Paging & Thrashing",
        "category": "Core CS",
        "sub_category": "OS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Google", "Qualcomm", "Cisco"],
        "concept_background": (
            "Virtual memory gives each process the illusion of a huge contiguous address space by mapping fixed-size virtual pages "
            "to physical RAM frames via Page Tables + MMU + TLB."
        ),
        "description": "Explain Virtual Memory and Paging. What is a Page Fault, what is Thrashing, and what is Belady's Anomaly?",
        "expected_keywords": ["virtual memory", "paging", "page fault", "TLB", "thrashing", "Belady", "FIFO", "LRU"],
        "hints": [
            "Separate virtual addresses (used by program) from physical frames (in RAM).",
            "Page fault = requested page isn't in RAM and must be loaded from disk. Thrashing = spending more time swapping than executing.",
            "Belady's anomaly: in FIFO page replacement, adding MORE frames can paradoxically cause MORE page faults (LRU doesn't suffer from it)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Paging:** Divides virtual memory into pages and physical RAM into frames of equal size, eliminating external fragmentation.\n"
            "- **Page Fault:** Hardware trap when a valid page isn't currently mapped in RAM; OS loads it from swap/disk.\n"
            "- **Thrashing:** Total working sets exceed physical RAM -> continuous page swapping drops CPU utilization sharply.\n"
            "- **Belady's Anomaly:** FIFO can produce more faults with more frames; stack algorithms like LRU/Optimal never do."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Memory Management",
        "tags": ["virtual-memory", "paging", "os"],
        "xp_reward": 100,
    },
    {
        "id": "os_004",
        "title": "Semaphore vs Mutex",
        "category": "Core CS",
        "sub_category": "OS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Microsoft", "Cisco", "Samsung", "Oracle"],
        "concept_background": (
            "A Mutex is a locking mechanism with ownership (only the acquiring thread can unlock it). "
            "A Semaphore is a signaling counter without ownership—any thread can signal (`post`) to wake waiting threads."
        ),
        "description": "What is the exact difference between a Mutex and a Semaphore? Why isn't a Binary Semaphore identical to a Mutex?",
        "expected_keywords": ["ownership", "locking", "signaling", "counting", "binary", "priority inversion", "wait", "signal"],
        "hints": [
            "Ask: who is allowed to release a Mutex vs who can signal a Semaphore?",
            "Mutex = ownership + mutual exclusion; Semaphore = integer counter for signaling / bounding N resources.",
            "Because Mutex has ownership, OS can apply Priority Inheritance to fix priority inversion—impossible with semaphores."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Mutex (Locking & Ownership):** Binary state owned by the thread that locked it; only that thread should unlock it. Supports priority inheritance.\n"
            "- **Semaphore (Signaling & Counting):** Integer counter incremented by `signal()` / decremented by `wait()`. Any thread can signal (great for Producer-Consumer)."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Synchronization",
        "tags": ["semaphore", "mutex", "os"],
        "xp_reward": 100,
    },

    # =========================================================================
    # CORE CS — Computer Networks (4 questions)
    # =========================================================================
    {
        "id": "cn_001",
        "title": "TCP vs UDP & 3-Way Handshake",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["Amazon", "Cisco", "Flipkart", "TCS"],
        "concept_background": (
            "Transport layer protocols trade off reliability against latency: TCP adds sequence numbers, ACKs, and congestion control, "
            "while UDP sends datagrams immediately with minimal header overhead."
        ),
        "description": "Compare TCP and UDP (reliability, ordering, overhead, use cases) and explain the TCP 3-way handshake.",
        "expected_keywords": ["SYN", "SYN-ACK", "ACK", "reliable", "connection-oriented", "connectionless", "congestion", "streaming", "DNS"],
        "hints": [
            "Think why video calls prefer UDP while web pages / file downloads use TCP.",
            "Explain SYN -> SYN-ACK -> ACK sequence number synchronization.",
            "Mention flow control (sliding window) and congestion control in TCP vs lightweight 8-byte UDP header."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **TCP:** Connection-oriented, guaranteed ordered delivery, retransmissions, flow & congestion control. Used in HTTP/HTTPS, SSH, DB connections.\n"
            "- **UDP:** Connectionless, no ordering/retransmit guarantees, ultra-low latency. Used in DNS, WebRTC video calls, online gaming.\n"
            "- **3-Way Handshake:** Client sends `SYN(seq=x)` -> Server replies `SYN-ACK(seq=y, ack=x+1)` -> Client sends `ACK(ack=y+1)`."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Transport Protocols",
        "tags": ["tcp", "udp", "cn"],
        "xp_reward": 50,
    },
    {
        "id": "cn_002",
        "title": "OSI Model Layer for IP Routing",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["Cisco", "TCS", "Accenture"],
        "concept_background": (
            "OSI Layer 2 switches forward frames inside a LAN via MAC addresses; Layer 3 routers forward packets across networks via IP addresses."
        ),
        "description": "At which layer of the OSI model do IP addressing and packet routing across different networks happen?",
        "options": [
            "A) Layer 2 — Data Link Layer",
            "B) Layer 3 — Network Layer",
            "C) Layer 4 — Transport Layer",
            "D) Layer 7 — Application Layer",
        ],
        "correct_option": "B) Layer 3 — Network Layer",
        "hints": [
            "MAC addresses live at Layer 2; ports live at Layer 4.",
            "Routers inspect IP headers to pick the next hop.",
            "Layer 3 (Network Layer) handles logical IP addressing and routing."
        ],
        "solution_code": "",
        "solution_explanation": "**B) Layer 3 — Network Layer** handles logical addressing (IPv4/IPv6) and routing packets across networks.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "OSI Architecture",
        "tags": ["osi-model", "cn"],
        "xp_reward": 50,
    },
    {
        "id": "cn_003",
        "title": "What Happens When You Type google.com in Browser?",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Google", "Amazon", "Microsoft", "Atlassian"],
        "concept_background": (
            "Loading one webpage exercises nearly the entire CS stack: local caches, DNS hierarchy, TCP 3-way handshake, TLS encryption, HTTP request/response, and DOM rendering."
        ),
        "description": "Walk through every major network and browser step that happens from typing `https://google.com` and pressing Enter until the page renders.",
        "expected_keywords": ["DNS", "IP", "TCP", "SYN", "TLS", "HTTPS", "HTTP", "server", "HTML", "DOM", "CSS"],
        "hints": [
            "Follow chronological order: Name -> IP -> Connection -> Encryption -> Request -> Render.",
            "Cover DNS lookup (Browser/OS cache -> Resolver -> Root -> TLD -> Authoritative), TCP handshake, and TLS handshake.",
            "Finish with HTTP GET request, 200 OK response, HTML/CSSOM parsing, Render Tree, and paint."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **DNS Resolution:** Check browser/OS/router cache; otherwise query recursive resolver -> Root -> `.com` TLD -> Google's authoritative NS to get IP.\n"
            "2. **TCP Connection:** 3-way handshake (`SYN`, `SYN-ACK`, `ACK`) on port 443.\n"
            "3. **TLS Handshake:** Verify server certificate, negotiate cipher suite, derive symmetric session key.\n"
            "4. **HTTP Request/Response:** Browser sends encrypted `GET /`, server returns `200 OK` HTML.\n"
            "5. **Browser Rendering:** Parse HTML -> DOM, CSS -> CSSOM, combine into Render Tree, Layout, and Paint."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "End-to-End Web Flow",
        "tags": ["dns", "http", "tcp", "cn"],
        "xp_reward": 200,
    },
    {
        "id": "cn_004",
        "title": "HTTP vs HTTPS & TLS Handshake",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Paytm", "Razorpay", "Microsoft"],
        "concept_background": (
            "TLS combines asymmetric cryptography (for identity verification & safe key exchange) with symmetric encryption (AES/ChaCha20) for fast bulk data transfer."
        ),
        "description": "How does HTTPS secure data compared to HTTP? Explain why TLS uses BOTH asymmetric and symmetric encryption.",
        "expected_keywords": ["TLS", "asymmetric", "symmetric", "certificate", "CA", "public key", "session key", "encryption"],
        "hints": [
            "Asymmetric encryption (RSA/ECDHE) is too slow for gigabytes of traffic; symmetric encryption can't safely share keys over an open wire.",
            "Certificates signed by a trusted CA verify the server really owns the domain.",
            "Handshake uses asymmetric keys to agree on a shared symmetric session key, then switches to symmetric encryption."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Why Both:** Asymmetric crypto (public/private keys + CA certificate) solves identity authentication & key exchange without pre-shared secrets; "
            "once a shared symmetric session key is established, symmetric crypto (e.g., AES-GCM) encrypts payload traffic 100x faster."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Web Security",
        "tags": ["https", "tls", "cn"],
        "xp_reward": 100,
    },

    # =========================================================================
    # SQL (6 questions)
    # =========================================================================
    {
        "id": "sql_001",
        "title": "Second Highest Salary",
        "category": "SQL",
        "sub_category": "Subqueries & Aggregation",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "TCS", "Infosys", "Oracle"],
        "concept_background": (
            "Wrapping a scalar subquery in `SELECT (...)` guarantees SQL returns `NULL` when no second distinct row exists—whereas bare `LIMIT 1 OFFSET 1` returns zero rows."
        ),
        "description": (
            "Write a SQL query to return the second highest distinct salary from `Employee(Id, Salary)` as `SecondHighestSalary`. "
            "Return `NULL` if no second highest exists."
        ),
        "examples": [
            {"input": "Employee: [(1,100), (2,200), (3,300)]", "output": "200"},
            {"input": "Employee: [(1,100)]", "output": "NULL"},
        ],
        "constraints": ["Handle duplicate max salaries and single-row tables"],
        "starter_code": "SELECT\n    -- Write your SQL query here\nAS SecondHighestSalary;\n",
        "test_cases": [],
        "hints": [
            "Using MAX(Salary) on rows strictly less than the global MAX(Salary) handles duplicates and returns NULL automatically!",
            "Alternatively use DISTINCT + ORDER BY Salary DESC + LIMIT 1 OFFSET 1 inside a scalar SELECT.",
            "SELECT MAX(Salary) AS SecondHighestSalary FROM Employee WHERE Salary < (SELECT MAX(Salary) FROM Employee);"
        ],
        "solution_code": (
            "SELECT MAX(Salary) AS SecondHighestSalary\n"
            "FROM Employee\n"
            "WHERE Salary < (SELECT MAX(Salary) FROM Employee);\n"
        ),
        "solution_explanation": (
            "1. Inner query finds the highest salary.\n"
            "2. Outer query filters strictly below that maximum.\n"
            "3. `MAX(Salary)` returns the next highest value or `NULL` if no smaller salary exists."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Filtered Aggregation",
        "tags": ["sql", "aggregation", "subquery"],
        "xp_reward": 50,
    },
    {
        "id": "sql_002",
        "title": "Department-wise Highest Salary",
        "category": "SQL",
        "sub_category": "Joins & Window Functions",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Oracle", "Adobe"],
        "concept_background": (
            "Window functions like `DENSE_RANK() OVER (PARTITION BY DepartmentId ORDER BY Salary DESC)` rank rows inside each department without collapsing ties."
        ),
        "description": (
            "Given `Employee(Id, Name, Salary, DepartmentId)` and `Department(Id, Name)`, "
            "find all employees who earn the highest salary in each department (include ties)."
        ),
        "examples": [
            {"input": "IT: Alice 90k, Bob 90k; HR: Carol 75k", "output": "IT | Alice | 90000, IT | Bob | 90000, HR | Carol | 75000"},
        ],
        "constraints": ["Include ties for top salary in a department"],
        "starter_code": "SELECT Department, Employee, Salary\nFROM (\n    -- Use DENSE_RANK() or IN (SELECT DepartmentId, MAX(Salary)...)\n) t\nWHERE rnk = 1;\n",
        "test_cases": [],
        "hints": [
            "Why does simple GROUP BY fail when you also need the employee Name?",
            "Use a CTE/subquery with DENSE_RANK() OVER (PARTITION BY DepartmentId ORDER BY Salary DESC) = 1.",
            "Join Employee with Department and filter where rnk = 1."
        ],
        "solution_code": (
            "WITH Ranked AS (\n"
            "    SELECT\n"
            "        d.Name AS Department,\n"
            "        e.Name AS Employee,\n"
            "        e.Salary,\n"
            "        DENSE_RANK() OVER (PARTITION BY e.DepartmentId ORDER BY e.Salary DESC) AS rnk\n"
            "    FROM Employee e\n"
            "    JOIN Department d ON e.DepartmentId = d.Id\n"
            ")\n"
            "SELECT Department, Employee, Salary\n"
            "FROM Ranked\n"
            "WHERE rnk = 1;\n"
        ),
        "solution_explanation": (
            "1. Join `Employee` and `Department` to bring department names.\n"
            "2. Partition by `DepartmentId` and rank descending using `DENSE_RANK()` so tied earners both get `rnk = 1`.\n"
            "3. Filter `WHERE rnk = 1`."
        ),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "pattern": "Window Function Partitioning",
        "tags": ["sql", "window-functions", "join"],
        "xp_reward": 100,
    },
    {
        "id": "sql_003",
        "title": "Find Duplicate Emails",
        "category": "SQL",
        "sub_category": "GROUP BY & HAVING",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["TCS", "Infosys", "Wipro", "Zoho"],
        "concept_background": (
            "`WHERE` filters individual rows BEFORE grouping; `HAVING` filters grouped aggregates AFTER `GROUP BY`."
        ),
        "description": "Write a SQL query to return all duplicate `Email` values in `Person(Id, Email)`.",
        "examples": [
            {"input": "[(1,'a@b.com'), (2,'c@d.com'), (3,'a@b.com')]", "output": "a@b.com"},
        ],
        "constraints": ["Return each duplicate email once"],
        "starter_code": "SELECT Email\nFROM Person\nGROUP BY Email\nHAVING ...;\n",
        "test_cases": [],
        "hints": [
            "Group rows by Email so identical emails share one group.",
            "Filter groups using HAVING instead of WHERE.",
            "HAVING COUNT(*) > 1."
        ],
        "solution_code": (
            "SELECT Email\n"
            "FROM Person\n"
            "GROUP BY Email\n"
            "HAVING COUNT(*) > 1;\n"
        ),
        "solution_explanation": (
            "1. `GROUP BY Email` collapses identical emails.\n"
            "2. `HAVING COUNT(*) > 1` keeps only emails appearing two or more times."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "GROUP BY + HAVING",
        "tags": ["sql", "group-by", "having"],
        "xp_reward": 50,
    },
    {
        "id": "sql_004",
        "title": "Employees Earning More Than Their Managers",
        "category": "SQL",
        "sub_category": "Self Join",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Capgemini"],
        "concept_background": (
            "A Self-Join aliases the same table twice (`e` for employee, `m` for manager) to compare attributes across parent-child rows."
        ),
        "description": (
            "Table `Employee(Id, Name, Salary, ManagerId)` stores each employee's manager ID. "
            "Write a SQL query to find employees whose salary is strictly higher than their manager's salary."
        ),
        "examples": [
            {"input": "Joe (70k, Mgr=3), Sam (60k, Id=3)", "output": "Joe"},
        ],
        "constraints": ["Handle NULL ManagerId safely via INNER JOIN"],
        "starter_code": "SELECT e.Name AS Employee\nFROM Employee e\nJOIN Employee m ON ...;\n",
        "test_cases": [],
        "hints": [
            "Join Employee with itself under two aliases: employee e and manager m.",
            "Match e.ManagerId = m.Id.",
            "Filter WHERE e.Salary > m.Salary."
        ],
        "solution_code": (
            "SELECT e.Name AS Employee\n"
            "FROM Employee e\n"
            "JOIN Employee m ON e.ManagerId = m.Id\n"
            "WHERE e.Salary > m.Salary;\n"
        ),
        "solution_explanation": (
            "1. Alias `Employee` as `e` (subordinate) and `m` (manager).\n"
            "2. Join on `e.ManagerId = m.Id` (automatically skips top boss with NULL ManagerId).\n"
            "3. Keep rows where `e.Salary > m.Salary`."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Self-Join",
        "tags": ["sql", "self-join"],
        "xp_reward": 50,
    },
    {
        "id": "sql_005",
        "title": "Consecutive Numbers (Self-Join / LAG)",
        "category": "SQL",
        "sub_category": "Window Functions",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Oracle", "Meta"],
        "concept_background": (
            "Comparing consecutive rows in SQL can be done cleanly with `LAG(Num, 1)` and `LAG(Num, 2)` window functions or a 3-way self-join on `Id`."
        ),
        "description": "Find all distinct `Num` values that appear at least three times consecutively in `Logs(Id, Num)`.",
        "examples": [
            {"input": "[(1,1),(2,1),(3,1),(4,2)]", "output": "1"},
        ],
        "constraints": ["Id increases by 1"],
        "starter_code": "SELECT DISTINCT Num AS ConsecutiveNums\nFROM (\n    -- Use LAG() or 3-way join\n) t;\n",
        "test_cases": [],
        "hints": [
            "Compare each row with the 2 rows directly before it.",
            "Try LAG(Num, 1) OVER (ORDER BY Id) and LAG(Num, 2) OVER (ORDER BY Id).",
            "Filter WHERE Num = prev1 AND Num = prev2, and select DISTINCT Num."
        ],
        "solution_code": (
            "SELECT DISTINCT Num AS ConsecutiveNums\n"
            "FROM (\n"
            "    SELECT\n"
            "        Num,\n"
            "        LAG(Num, 1) OVER (ORDER BY Id) AS prev1,\n"
            "        LAG(Num, 2) OVER (ORDER BY Id) AS prev2\n"
            "    FROM Logs\n"
            ") t\n"
            "WHERE Num = prev1 AND Num = prev2;\n"
        ),
        "solution_explanation": (
            "1. `LAG(Num, 1)` and `LAG(Num, 2)` fetch the previous two values ordered by `Id`.\n"
            "2. Check equality across all three.\n"
            "3. `DISTINCT` avoids repeating numbers appearing 4+ times in a row."
        ),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "pattern": "Window LAG",
        "tags": ["sql", "window-functions", "self-join"],
        "xp_reward": 100,
    },
    {
        "id": "sql_006",
        "title": "INNER JOIN vs LEFT JOIN Output",
        "category": "SQL",
        "sub_category": "Joins",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Accenture"],
        "concept_background": (
            "INNER JOIN outputs only intersecting matches; LEFT JOIN preserves all left-table rows and pads unmatched right columns with NULL."
        ),
        "description": "Given Table A (ids: 1, 2, 3) and Table B (ids: 2, 3, 4), how many rows does `A LEFT JOIN B ON A.id = B.id` return?",
        "options": [
            "A) 2 rows (ids 2, 3)",
            "B) 3 rows (ids 1 with NULL, 2, 3)",
            "C) 4 rows (ids 1, 2, 3, 4)",
            "D) 9 rows (Cartesian product)",
        ],
        "correct_option": "B) 3 rows (ids 1 with NULL, 2, 3)",
        "hints": [
            "LEFT JOIN keeps every row from the LEFT table (A).",
            "Row id=1 in A has no match in B, so B's columns become NULL instead of dropping the row.",
            "A has 3 unique rows -> 3 output rows."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**B) 3 rows** because LEFT JOIN retains every row of Table A (`1, 2, 3`). "
            "Row `1` gets `NULL` for Table B columns; `4` from Table B is excluded."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "SQL Join Semantics",
        "tags": ["sql", "joins"],
        "xp_reward": 50,
    },

    # =========================================================================
    # PYTHON INTERNALS (7 questions)
    # =========================================================================
    {
        "id": "py_001",
        "title": "Mutable Default Argument Trap",
        "category": "Python",
        "sub_category": "Python Internals",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Infosys", "TCS", "Amazon", "Zoho"],
        "concept_background": (
            "In Python, default function arguments are evaluated ONCE at function definition (`def`) time, NOT on each call. "
            "Mutating a default list/dict persists across subsequent calls!"
        ),
        "description": (
            "What is the output of this Python snippet?\n\n"
            "```python\n"
            "def add_item(x, items=[]):\n"
            "    items.append(x)\n"
            "    return items\n\n"
            "print(add_item(1))\n"
            "print(add_item(2))\n"
            "```"
        ),
        "options": [
            "A) [1] then [2]",
            "B) [1] then [1, 2]",
            "C) [1] then TypeError",
            "D) [] then [2]",
        ],
        "correct_option": "B) [1] then [1, 2]",
        "hints": [
            "When does Python create the default `[]` object?",
            "Default values live on `func.__defaults__`, shared across every call that omits `items`.",
            "Fix pattern in real code: `def add_item(x, items=None): if items is None: items = []`."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**B) [1] then [1, 2]**. Python evaluates `items=[]` once when `def add_item` executes, so both calls mutate the exact same list object. "
            "Always default mutable params to `None` and allocate inside the function body."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Function Binding Semantics",
        "tags": ["python-internals", "pitfalls"],
        "xp_reward": 100,
    },
    {
        "id": "py_002",
        "title": "Python Global Interpreter Lock (GIL)",
        "category": "Python",
        "sub_category": "Concurrency",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Flipkart", "Atlassian", "Razorpay"],
        "concept_background": (
            "CPython uses reference counting for memory safety. Rather than locking every single object's refcount, "
            "the GIL ensures only one thread executes Python bytecode at a time per process."
        ),
        "description": (
            "What is the Global Interpreter Lock (GIL) in CPython? "
            "When do Python threads still help (I/O-bound vs CPU-bound), and how do you achieve true multi-core CPU parallelism?"
        ),
        "expected_keywords": ["CPython", "bytecode", "one thread", "reference counting", "I/O bound", "CPU bound", "multiprocessing"],
        "hints": [
            "Why does CPython have a GIL in the first place?",
            "Threads release the GIL during blocking I/O (network/disk/sleep), so I/O-bound concurrency works great.",
            "For CPU-bound tasks, use `multiprocessing` (separate processes, each with its own interpreter & GIL) or C extensions."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **What it is:** A mutex in CPython allowing only one thread to execute Python bytecode at once, protecting internal reference counts.\n"
            "- **I/O-bound:** Threads release the GIL while waiting on sockets/files -> `threading` / `asyncio` work well.\n"
            "- **CPU-bound:** Threads contend on one core -> use `multiprocessing` / `ProcessPoolExecutor` for true multi-core execution."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "CPython Runtime",
        "tags": ["gil", "python-internals", "concurrency"],
        "xp_reward": 100,
    },
    {
        "id": "py_003",
        "title": "How Does Python dict Work Under the Hood?",
        "category": "Python",
        "sub_category": "Data Structure Internals",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Google", "Amazon", "Flipkart"],
        "concept_background": (
            "Python `dict` is a compact hash table using open addressing. Since Python 3.7+, it preserves insertion order using a dense array of entries paired with a sparse index table."
        ),
        "description": "Explain how Python's `dict` achieves O(1) average lookup, why keys must be hashable/immutable, and how hash collisions are resolved.",
        "expected_keywords": ["hash", "hashable", "immutable", "open addressing", "probing", "O(1)", "resize", "order"],
        "hints": [
            "What happens if a key's value mutates after inserting into a dict?",
            "Python computes `hash(key)` & mask -> index into sparse table, and resolves collisions via open addressing (pseudo-random probing).",
            "Keys need `__hash__` and `__eq__`; dicts automatically resize when ~2/3 full to keep lookup O(1)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **Hashing:** Computes `hash(key)` masked to table size for O(1) slot lookup.\n"
            "2. **Hashable Keys:** Keys must be immutable (`int`, `str`, `tuple` of immutables) so their hash never changes mid-lookup.\n"
            "3. **Collisions & Order:** Uses open addressing with probing; stores entries densely to preserve insertion order while saving ~20% RAM."
        ),
        "time_complexity": "O(1) avg",
        "space_complexity": "O(n)",
        "pattern": "Hash Table Internals",
        "tags": ["dict", "hash-map", "python-internals"],
        "xp_reward": 100,
    },
    {
        "id": "py_004",
        "title": "Shallow Copy vs Deep Copy",
        "category": "Python",
        "sub_category": "Python Internals",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Cognizant"],
        "concept_background": (
            "`copy.copy()` (or `lst[:]`) creates a new outer container but shares references to nested inner objects. `copy.deepcopy()` recursively clones everything."
        ),
        "description": (
            "What prints?\n\n"
            "```python\n"
            "import copy\n"
            "a = [[1, 2], [3, 4]]\n"
            "b = copy.copy(a)\n"
            "b[0].append(99)\n"
            "print(a[0])\n"
            "```"
        ),
        "options": [
            "A) [1, 2]",
            "B) [1, 2, 99]",
            "C) [[1, 2], 99]",
            "D) AttributeError",
        ],
        "correct_option": "B) [1, 2, 99]",
        "hints": [
            "`copy.copy` makes a shallow copy—only the outer list is new.",
            "`a[0]` and `b[0]` still point to the exact same inner list `[1, 2]`.",
            "Only `copy.deepcopy(a)` clones nested lists independently."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**B) [1, 2, 99]**. `copy.copy(a)` copies only top-level references, so `b[0]` aliases `a[0]`. Mutating `b[0]` also mutates `a[0]`."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Reference Semantics",
        "tags": ["python-internals", "memory"],
        "xp_reward": 50,
    },
    {
        "id": "py_005",
        "title": "Write a Timing Decorator with functools.wraps",
        "category": "Python",
        "sub_category": "Decorators",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Zoho", "Paytm", "Infosys"],
        "concept_background": (
            "Decorators are higher-order functions that wrap another function to add cross-cutting behavior (logging, timing, auth) cleanly. "
            "`@functools.wraps(func)` preserves original `__name__` and `__doc__`."
        ),
        "description": (
            "Implement a Python decorator `timer(func)` that measures execution duration using `time.perf_counter()`, "
            "prints elapsed seconds, and returns the original function's return value while preserving metadata via `functools.wraps`."
        ),
        "examples": [
            {"input": "@timer\ndef add(a, b): return a + b", "output": "Returns a + b and logs duration"},
        ],
        "constraints": ["Support arbitrary *args and **kwargs"],
        "starter_code": "import functools\nimport time\n\ndef timer(func):\n    pass\n",
        "test_cases": [],
        "hints": [
            "A decorator defines an inner `wrapper(*args, **kwargs)` and returns `wrapper`.",
            "Decorate `wrapper` with `@functools.wraps(func)`.",
            "Record `start = time.perf_counter()`, call `res = func(*args, **kwargs)`, compute `time.perf_counter() - start`, return `res`."
        ],
        "solution_code": (
            "import functools\n"
            "import time\n\n"
            "def timer(func):\n"
            "    @functools.wraps(func)\n"
            "    def wrapper(*args, **kwargs):\n"
            "        start = time.perf_counter()\n"
            "        result = func(*args, **kwargs)\n"
            "        elapsed = time.perf_counter() - start\n"
            "        print(f'{func.__name__} took {elapsed:.4f}s')\n"
            "        return result\n"
            "    return wrapper\n"
        ),
        "solution_explanation": (
            "1. `@functools.wraps(func)` copies `__name__` and docstring onto `wrapper`.\n"
            "2. `*args, **kwargs` forwards any positional/keyword arguments.\n"
            "3. Capture `result`, log duration, and return `result`."
        ),
        "time_complexity": "O(1) overhead",
        "space_complexity": "O(1)",
        "pattern": "Higher-Order Wrapper",
        "tags": ["decorators", "python-internals"],
        "xp_reward": 100,
    },
    {
        "id": "py_006",
        "title": "Generators & Memory Efficiency",
        "category": "Python",
        "sub_category": "Iterators",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Google", "Infosys", "Flipkart"],
        "concept_background": (
            "Unlike lists that allocate all N items in RAM upfront, generators produce values lazily on demand using `yield`, keeping memory at O(1)."
        ),
        "description": "Write a generator function `fibonacci_gen(n)` that yields the first `n` Fibonacci numbers starting from 0 (`0, 1, 1, 2, 3, ...`).",
        "examples": [
            {"input": "list(fibonacci_gen(5))", "output": "[0, 1, 1, 2, 3]"},
        ],
        "constraints": ["Use O(1) memory with yield"],
        "starter_code": "def fibonacci_gen(n: int):\n    pass\n",
        "test_cases": [],
        "hints": [
            "Maintain two state variables `a, b = 0, 1`.",
            "Loop `n` times: `yield a`, then `a, b = b, a + b`.",
            "Each `next()` resumes directly after `yield`."
        ],
        "solution_code": (
            "def fibonacci_gen(n: int):\n"
            "    a, b = 0, 1\n"
            "    for _ in range(n):\n"
            "        yield a\n"
            "        a, b = b, a + b\n"
        ),
        "solution_explanation": (
            "1. Initialize `a, b = 0, 1`.\n"
            "2. `yield a` pauses execution and emits one value at a time.\n"
            "3. Only two integers live in memory regardless of how large `n` is."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Lazy Generator",
        "tags": ["generator", "yield", "python-internals"],
        "xp_reward": 100,
    },
    {
        "id": "py_007",
        "title": "Python Memory Management & Garbage Collection",
        "category": "Python",
        "sub_category": "Runtime Internals",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Atlassian", "Morgan Stanley"],
        "concept_background": (
            "CPython primarily frees memory immediately when an object's reference count hits 0, and pairs it with a generational cyclic GC to break reference cycles (`a -> b -> a`)."
        ),
        "description": "How does Python manage memory and garbage collection? Why isn't reference counting alone enough?",
        "expected_keywords": ["reference counting", "cyclic", "garbage collector", "generation", "gc", "refcount"],
        "hints": [
            "What happens if object A references B and B references A when nothing else points to them?",
            "Reference counts stay at 1 even though both are unreachable—that's a reference cycle.",
            "CPython uses Reference Counting (immediate cleanup) + Generational Cyclic GC (generations 0, 1, 2) to reclaim cycles."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **Reference Counting:** Every PyObject tracks references; hitting 0 frees memory immediately.\n"
            "2. **Cyclic Garbage Collector:** Reference cycles (`a.ref = b; b.ref = a`) never hit refcount 0. A generational mark-and-sweep GC (Gen 0, 1, 2) periodically detects and breaks unreachable cycles."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Memory Lifecycle",
        "tags": ["memory-management", "garbage-collection", "python-internals"],
        "xp_reward": 100,
    },

    # =========================================================================
    # OOP & LLD (6 questions)
    # =========================================================================
    {
        "id": "oop_001",
        "title": "MinStack in O(1) Time",
        "category": "OOP",
        "sub_category": "Data Structure Design",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Bloomberg", "Flipkart"],
        "concept_background": (
            "By storing the running minimum alongside each pushed element (or in an auxiliary stack), popping automatically restores the previous minimum in O(1) without rescanning."
        ),
        "description": "Design a `MinStack` class supporting `push(val)`, `pop()`, `top()`, and `getMin()`, all in O(1) time.",
        "examples": [
            {"input": "push(-2), push(0), push(-3), getMin(), pop(), top(), getMin()", "output": "-3, 0, -2"},
        ],
        "constraints": ["All methods must run in O(1) time"],
        "starter_code": (
            "class MinStack:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def push(self, val: int) -> None:\n"
            "        pass\n\n"
            "    def pop(self) -> None:\n"
            "        pass\n\n"
            "    def top(self) -> int:\n"
            "        pass\n\n"
            "    def getMin(self) -> int:\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "What happens to the minimum if you pop the current minimum element?",
            "Maintain a parallel `min_stack` (or store `(val, curr_min)` tuples in one stack).",
            "On push(val): curr_min = min(val, stack[-1][1]) if stack else val; stack.append((val, curr_min))."
        ],
        "solution_code": (
            "class MinStack:\n"
            "    def __init__(self):\n"
            "        self.stack = []  # (value, min_so_far)\n\n"
            "    def push(self, val: int) -> None:\n"
            "        curr_min = val if not self.stack else min(val, self.stack[-1][1])\n"
            "        self.stack.append((val, curr_min))\n\n"
            "    def pop(self) -> None:\n"
            "        self.stack.pop()\n\n"
            "    def top(self) -> int:\n"
            "        return self.stack[-1][0]\n\n"
            "    def getMin(self) -> int:\n"
            "        return self.stack[-1][1]\n"
        ),
        "solution_explanation": (
            "1. Store tuples `(val, current_min)` on `self.stack`.\n"
            "2. Every stack frame remembers the minimum of all elements beneath and including it.\n"
            "3. `push`, `pop`, `top`, and `getMin` all finish in O(1)."
        ),
        "time_complexity": "O(1) per op",
        "space_complexity": "O(n)",
        "pattern": "Auxiliary State Stack",
        "tags": ["oop", "stack", "design"],
        "xp_reward": 100,
    },
    {
        "id": "oop_002",
        "title": "Four Pillars of OOP",
        "category": "OOP",
        "sub_category": "OOP Concepts",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["TCS", "Infosys", "Accenture", "Amazon"],
        "concept_background": (
            "OOP structures software around objects bundling state and behavior: Encapsulation protects state, Abstraction hides complexity, "
            "Inheritance reuses interfaces/code, and Polymorphism allows uniform calls across different types."
        ),
        "description": "Explain the 4 pillars of OOP (Encapsulation, Abstraction, Inheritance, Polymorphism) with clear real-world examples and how Python implements them.",
        "expected_keywords": ["encapsulation", "abstraction", "inheritance", "polymorphism", "abc", "private", "override"],
        "hints": [
            "Clearly distinguish Encapsulation (bundling + hiding state) from Abstraction (exposing essential contract while hiding implementation).",
            "Mention `abc.ABC` / `@abstractmethod` for abstraction and `_` / `__` naming conventions in Python.",
            "Include runtime polymorphism (method overriding / duck typing)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Encapsulation:** Bundling data + methods and restricting direct access (e.g., `_balance` with getter/setter validation).\n"
            "- **Abstraction:** Exposing what an object does while hiding how (`ABC` interface `PaymentGateway.pay()`).\n"
            "- **Inheritance:** Child class extends parent behavior (`SavingsAccount(Account)`).\n"
            "- **Polymorphism:** Same interface behaving differently per type (`dog.speak()` vs `cat.speak()`, method overriding)."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "OOP Foundations",
        "tags": ["oop", "encapsulation", "polymorphism"],
        "xp_reward": 50,
    },
    {
        "id": "oop_003",
        "title": "SOLID Principle Violation — Square/Rectangle",
        "category": "OOP",
        "sub_category": "SOLID",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Microsoft", "Flipkart", "Atlassian"],
        "concept_background": (
            "SOLID principles guide maintainable OOP design. Liskov Substitution states subclasses must honor all behavioral contracts of their parent class."
        ),
        "description": (
            "A `Rectangle` class has independent `set_width` and `set_height`. A `Square` subclass overrides `set_width` to ALSO set height, "
            "breaking code expecting `area == w * h` after changing only width. Which SOLID principle is violated?"
        ),
        "options": [
            "A) Single Responsibility Principle",
            "B) Open/Closed Principle",
            "C) Liskov Substitution Principle",
            "D) Dependency Inversion Principle",
        ],
        "correct_option": "C) Liskov Substitution Principle",
        "hints": [
            "If you pass a Square wherever a Rectangle is expected, does it behave consistently?",
            "No—mutating width unexpectedly changes height too.",
            "Subtypes must be safely substitutable for base types -> Liskov Substitution Principle (LSP)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**C) Liskov Substitution Principle (LSP)**: Replacing a `Rectangle` with a `Square` breaks client expectations (`width` and `height` change independently). "
            "Instead, both should implement a shared immutable `Shape` interface."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "SOLID Principles",
        "tags": ["solid", "oop"],
        "xp_reward": 100,
    },
    {
        "id": "lld_001",
        "title": "Thread-Safe Singleton Pattern in Python",
        "category": "LLD",
        "sub_category": "Design Patterns",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Oracle", "Adobe"],
        "concept_background": (
            "A Singleton restricts instantiation to one global instance (e.g., DB connection pool or Logger). "
            "Double-checked locking ensures thread safety without acquiring a lock on every subsequent access."
        ),
        "description": (
            "Implement a thread-safe `Singleton` class in Python overriding `__new__` with `threading.Lock` using double-checked locking."
        ),
        "examples": [
            {"input": "s1 = Singleton(); s2 = Singleton(); s1 is s2", "output": "True"},
        ],
        "constraints": ["Must be thread-safe via double-checked locking"],
        "starter_code": (
            "import threading\n\n"
            "class Singleton:\n"
            "    _instance = None\n"
            "    _lock = threading.Lock()\n\n"
            "    def __new__(cls):\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "Override `__new__(cls)` to control object allocation before `__init__` runs.",
            "Check `if cls._instance is None:` before acquiring `with cls._lock:` AND check again inside the lock.",
            "Inside lock: `if cls._instance is None: cls._instance = super().__new__(cls)` then return `cls._instance`."
        ],
        "solution_code": (
            "import threading\n\n"
            "class Singleton:\n"
            "    _instance = None\n"
            "    _lock = threading.Lock()\n\n"
            "    def __new__(cls):\n"
            "        if cls._instance is None:\n"
            "            with cls._lock:\n"
            "                if cls._instance is None:\n"
            "                    cls._instance = super().__new__(cls)\n"
            "        return cls._instance\n"
        ),
        "solution_explanation": (
            "1. Outer `if cls._instance is None` avoids lock overhead once initialized.\n"
            "2. `with cls._lock` serializes simultaneous first-time callers.\n"
            "3. Inner `if` prevents a second queued thread from re-instantiating."
        ),
        "time_complexity": "O(1)",
        "space_complexity": "O(1)",
        "pattern": "Singleton / Double-Checked Locking",
        "tags": ["lld", "design-patterns", "threading"],
        "xp_reward": 100,
    },
    {
        "id": "lld_002",
        "title": "Design an LRU Cache in O(1)",
        "category": "LLD",
        "sub_category": "System Design",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Uber"],
        "concept_background": (
            "An LRU Cache needs O(1) key lookup (Hash Map) AND O(1) recency reordering/eviction (Doubly Linked List or Python's `OrderedDict`)."
        ),
        "description": (
            "Design an `LRUCache(capacity)` class supporting `get(key)` (returns value or -1, marks key recently used) "
            "and `put(key, value)` (updates/inserts and evicts least-recently-used key when capacity is exceeded), both in O(1) time."
        ),
        "examples": [
            {"input": "LRUCache(2); put(1,1); put(2,2); get(1); put(3,3); get(2)", "output": "1, -1"},
        ],
        "constraints": ["O(1) average time for get and put"],
        "starter_code": (
            "from collections import OrderedDict\n\n"
            "class LRUCache:\n"
            "    def __init__(self, capacity: int):\n"
            "        pass\n\n"
            "    def get(self, key: int) -> int:\n"
            "        pass\n\n"
            "    def put(self, key: int, value: int) -> None:\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "A plain dict gives O(1) lookup, while a doubly-linked list gives O(1) move-to-front and evict-from-tail.",
            "In Python, `collections.OrderedDict` combines a dict + doubly-linked list internally with `move_to_end` and `popitem(last=False)`.",
            "On get: move_to_end(key). On put: if key in cache, move_to_end; insert/update; if len > capacity, popitem(last=False)."
        ],
        "solution_code": (
            "from collections import OrderedDict\n\n"
            "class LRUCache:\n"
            "    def __init__(self, capacity: int):\n"
            "        self.capacity = capacity\n"
            "        self.cache = OrderedDict()\n\n"
            "    def get(self, key: int) -> int:\n"
            "        if key not in self.cache:\n"
            "            return -1\n"
            "        self.cache.move_to_end(key)\n"
            "        return self.cache[key]\n\n"
            "    def put(self, key: int, value: int) -> None:\n"
            "        if key in self.cache:\n"
            "            self.cache.move_to_end(key)\n"
            "        self.cache[key] = value\n"
            "        if len(self.cache) > self.capacity:\n"
            "            self.cache.popitem(last=False)\n"
        ),
        "solution_explanation": (
            "1. `OrderedDict` maintains a doubly-linked list of keys alongside the hash table.\n"
            "2. `move_to_end(key)` marks a key as most recently used in O(1).\n"
            "3. `popitem(last=False)` evicts the oldest key at the head in O(1)."
        ),
        "time_complexity": "O(1) per op",
        "space_complexity": "O(capacity)",
        "pattern": "HashMap + Doubly Linked List",
        "tags": ["lld", "hash-map", "design"],
        "xp_reward": 200,
    },
    {
        "id": "lld_003",
        "title": "Design a Parking Lot System (OOP/LLD)",
        "category": "LLD",
        "sub_category": "System Design",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Amazon", "Flipkart", "Uber", "Swiggy"],
        "concept_background": (
            "Good Low-Level Design separates entities (Vehicle, Spot, Ticket), encapsulates state cleanly, and uses Strategy/Factory patterns so pricing rules or vehicle types stay extensible."
        ),
        "description": (
            "Outline the classes, relationships, and design patterns for a multi-floor Parking Lot System supporting "
            "Bike/Car/Truck vehicles, Compact/Large/EV spots, entry tickets, hourly pricing strategies, and concurrent spot allocation."
        ),
        "expected_keywords": ["Vehicle", "ParkingSpot", "ParkingFloor", "Ticket", "Strategy", "Factory", "Singleton", "concurrency", "lock"],
        "hints": [
            "Start with core entities: ParkingLot -> ParkingFloor -> ParkingSpot, Vehicle, ParkingTicket.",
            "Use Factory for Vehicles/Spots and Strategy for PricingStrategy (hourly vs flat).",
            "Mention thread safety (locks/DB optimistic locking) when two entry gates look for the last spot simultaneously."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**Core Entities:** `ParkingLot` (Singleton), `ParkingFloor`, `ParkingSpot` (type, is_free, lock), `Vehicle` (enum: Bike/Car/Truck), `Ticket` (entry_time, spot_id).\n"
            "**Patterns:** `Strategy` for `SpotAllocationStrategy` (nearest-to-gate) & `PricingStrategy` (hourly/weekend); `Factory` for vehicle/spot creation.\n"
            "**Concurrency:** Acquire per-spot/floor lock before assigning a spot so two gates never double-book."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Clean OOP + Strategy/Factory",
        "tags": ["lld", "oop", "design-patterns", "parking-lot"],
        "xp_reward": 200,
    },
]
