"""
questions_core_extra.py - Extended DBMS, OS, CN, SQL, Python, C/C++, Java,
LLD, Stage 1 Quantitative Aptitude, and Stage 4 HR & Project Deep-Dive (36 questions)
"""

from __future__ import annotations
from typing import Any, Dict, List

EXTRA_CORE_QUESTIONS: List[Dict[str, Any]] = [
    # =========================================================================
    # SQL EXTENDED (4 questions)
    # =========================================================================
    {
        "id": "sql_007",
        "title": "Customers Who Never Ordered",
        "category": "SQL",
        "sub_category": "LEFT JOIN / NOT EXISTS",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["TCS", "Infosys", "Amazon", "Capgemini"],
        "concept_background": (
            "`LEFT JOIN ... WHERE right_id IS NULL` (or `NOT EXISTS`) safely finds anti-joins even when NULLs exist—unlike `NOT IN`, which silently returns 0 rows if any subquery value is NULL!"
        ),
        "description": (
            "Given `Customers(Id, Name)` and `Orders(Id, CustomerId)`, write a SQL query to find all customers who never placed any order."
        ),
        "examples": [
            {"input": "Customers: [(1,'Joe'),(2,'Henry')]; Orders: [(1,1)]", "output": "Henry"},
        ],
        "constraints": ["Avoid NOT IN trap with NULLs"],
        "starter_code": "SELECT c.Name AS Customers\nFROM Customers c\nLEFT JOIN Orders o ON ...\nWHERE ...;\n",
        "test_cases": [],
        "hints": [
            "Keep all Customers even if they have no matching row in Orders.",
            "Use LEFT JOIN Orders o ON c.Id = o.CustomerId.",
            "Filter rows with no order via WHERE o.Id IS NULL."
        ],
        "solution_code": (
            "SELECT c.Name AS Customers\n"
            "FROM Customers c\n"
            "LEFT JOIN Orders o ON c.Id = o.CustomerId\n"
            "WHERE o.Id IS NULL;\n"
        ),
        "solution_explanation": (
            "1. `LEFT JOIN` retains every customer.\n"
            "2. Customers without orders get `NULL` in `o.Id`.\n"
            "3. `WHERE o.Id IS NULL` isolates them cleanly."
        ),
        "time_complexity": "O(n + m)",
        "space_complexity": "O(1)",
        "pattern": "Anti-Join (LEFT JOIN + IS NULL)",
        "tags": ["sql", "joins"],
        "xp_reward": 50,
    },
    {
        "id": "sql_008",
        "title": "Rising Temperature (Compare Consecutive Dates)",
        "category": "SQL",
        "sub_category": "Self Join & Date Functions",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Adobe", "Oracle"],
        "concept_background": (
            "Self-joining a time-series table by date difference (`DATEDIFF(w1.RecordDate, w2.RecordDate) = 1`) handles missing calendar days accurately, whereas comparing `Id - 1` fails when IDs skip dates."
        ),
        "description": (
            "Given `Weather(Id, RecordDate, Temperature)`, find all `Id`s with higher temperature compared to the previous calendar day (yesterday)."
        ),
        "examples": [
            {"input": "(1, '2024-01-01', 10), (2, '2024-01-02', 25)", "output": "2"},
        ],
        "constraints": ["Handle gaps in dates safely"],
        "starter_code": "SELECT w1.Id\nFROM Weather w1\nJOIN Weather w2 ON DATEDIFF(w1.RecordDate, w2.RecordDate) = 1\nWHERE ...;\n",
        "test_cases": [],
        "hints": [
            "Compare each day w1 against yesterday w2.",
            "Join on DATEDIFF(w1.RecordDate, w2.RecordDate) = 1.",
            "Filter WHERE w1.Temperature > w2.Temperature."
        ],
        "solution_code": (
            "SELECT w1.Id\n"
            "FROM Weather w1\n"
            "JOIN Weather w2\n"
            "  ON DATEDIFF(w1.RecordDate, w2.RecordDate) = 1\n"
            "WHERE w1.Temperature > w2.Temperature;\n"
        ),
        "solution_explanation": "Joining on exact 1-day difference ensures missed days aren't falsely compared, then comparing temperatures selects warmer days.",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(1)",
        "pattern": "Date Self-Join",
        "tags": ["sql", "self-join"],
        "xp_reward": 100,
    },
    {
        "id": "sql_009",
        "title": "Find Nth Highest Salary (General N)",
        "category": "SQL",
        "sub_category": "Window Functions",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Oracle", "Flipkart"],
        "concept_background": (
            "`DENSE_RANK() OVER (ORDER BY Salary DESC)` assigns 1, 2, 3... without skipping ties, making any Nth distinct salary lookup clean and portable."
        ),
        "description": "Write a SQL query to find the 3rd highest distinct salary from `Employee(Id, Salary)` (generalizable to any N).",
        "examples": [
            {"input": "Salaries: [100, 200, 300, 300, 400], N = 3", "output": "200"},
        ],
        "constraints": ["Handle ties properly (dense rank)"],
        "starter_code": "SELECT DISTINCT Salary AS ThirdHighestSalary\nFROM (\n    SELECT Salary, DENSE_RANK() OVER (ORDER BY Salary DESC) AS rnk\n    FROM Employee\n) t\nWHERE rnk = 3;\n",
        "test_cases": [],
        "hints": [
            "ROW_NUMBER() breaks on ties; RANK() skips numbers after ties.",
            "Use DENSE_RANK() OVER (ORDER BY Salary DESC).",
            "Filter WHERE rnk = 3 (or N)."
        ],
        "solution_code": (
            "SELECT MAX(Salary) AS ThirdHighestSalary\n"
            "FROM (\n"
            "    SELECT Salary, DENSE_RANK() OVER (ORDER BY Salary DESC) AS rnk\n"
            "    FROM Employee\n"
            ") t\n"
            "WHERE rnk = 3;\n"
        ),
        "solution_explanation": "`DENSE_RANK()` keeps tied salaries at the same rank without skipping, and `MAX(Salary)` ensures `NULL` is returned if fewer than 3 distinct salaries exist.",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "pattern": "DENSE_RANK Ranking",
        "tags": ["sql", "window-functions"],
        "xp_reward": 100,
    },
    {
        "id": "sql_010",
        "title": "WHERE vs HAVING Clause Difference",
        "category": "SQL",
        "sub_category": "SQL Execution Order",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Wipro", "Accenture"],
        "concept_background": (
            "SQL executes `FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY`. Because `WHERE` runs before grouping, aggregate functions like `COUNT(*)` are invalid inside `WHERE`."
        ),
        "description": "Which query correctly returns departments with MORE than 5 employees earning over 50,000?",
        "options": [
            "A) SELECT dept FROM Emp WHERE COUNT(*) > 5 AND salary > 50000 GROUP BY dept;",
            "B) SELECT dept FROM Emp WHERE salary > 50000 GROUP BY dept HAVING COUNT(*) > 5;",
            "C) SELECT dept FROM Emp GROUP BY dept WHERE salary > 50000 HAVING COUNT(*) > 5;",
            "D) SELECT dept FROM Emp HAVING salary > 50000 AND COUNT(*) > 5 GROUP BY dept;",
        ],
        "correct_option": "B) SELECT dept FROM Emp WHERE salary > 50000 GROUP BY dept HAVING COUNT(*) > 5;",
        "hints": [
            "Filter individual rows (`salary > 50000`) BEFORE `GROUP BY`.",
            "Filter group aggregates (`COUNT(*) > 5`) AFTER `GROUP BY` using `HAVING`.",
            "Check SQL clause order: FROM -> WHERE -> GROUP BY -> HAVING."
        ],
        "solution_code": "",
        "solution_explanation": "**B** filters high-salary rows first via `WHERE`, groups by `dept`, then keeps groups with `COUNT(*) > 5` via `HAVING`.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "SQL Execution Pipeline",
        "tags": ["sql", "group-by", "having"],
        "xp_reward": 50,
    },

    # =========================================================================
    # CORE CS EXTENDED — DBMS, OS, CN (8 questions)
    # =========================================================================
    {
        "id": "dbms_005",
        "title": "Transaction Isolation Levels & Read Anomalies",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Amazon", "Google", "Flipkart", "Oracle"],
        "concept_background": (
            "SQL defines 4 isolation levels (Read Uncommitted, Read Committed, Repeatable Read, Serializable) trading concurrency speed against Dirty Reads, Non-Repeatable Reads, and Phantom Reads."
        ),
        "description": "Explain Dirty Read, Non-Repeatable Read, and Phantom Read, and map which SQL Isolation Levels prevent each.",
        "expected_keywords": ["Dirty Read", "Non-Repeatable Read", "Phantom Read", "Read Committed", "Repeatable Read", "Serializable", "MVCC"],
        "hints": [
            "Dirty read = reading uncommitted changes; Non-repeatable = same row changes mid-tx; Phantom = new rows appear in range query.",
            "Read Committed prevents Dirty Reads; Repeatable Read prevents Non-Repeatable Reads; Serializable prevents Phantoms.",
            "Bonus: PostgreSQL/InnoDB use MVCC snapshots so readers don't block writers."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Dirty Read:** Reading uncommitted writes that might roll back (prevented by **Read Committed+**).\n"
            "- **Non-Repeatable Read:** Re-reading the same row yields a different committed value (prevented by **Repeatable Read+**).\n"
            "- **Phantom Read:** Re-running a `WHERE` range query returns new rows inserted by another tx (prevented by **Serializable** / gap locks)."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Concurrency & Isolation",
        "tags": ["dbms", "transactions", "acid"],
        "xp_reward": 200,
    },
    {
        "id": "dbms_006",
        "title": "SQL vs NoSQL & CAP Theorem",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Uber", "Flipkart", "Atlassian"],
        "concept_background": (
            "CAP Theorem states during a network Partition (P), a distributed datastore must choose between strong Consistency (C) and Availability (A). SQL fits structured ACID relations; NoSQL scales horizontally for flexible/high-write workloads."
        ),
        "description": "When do you choose SQL (PostgreSQL/MySQL) vs NoSQL (MongoDB/Cassandra/Redis)? Also explain the CAP Theorem.",
        "expected_keywords": ["ACID", "schema", "joins", "horizontal", "sharding", "Consistency", "Availability", "Partition"],
        "hints": [
            "Compare structured joins + ACID transactions vs schema flexibility + horizontal sharding.",
            "CAP: Consistency, Availability, Partition Tolerance—since network partitions happen, choose CP vs AP.",
            "Examples: Banking ledger -> SQL (CP); Social feed / IoT telemetry -> NoSQL (AP/eventual consistency)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **SQL:** Relational schema, multi-table JOINs, strict ACID (payments, orders, inventory).\n"
            "- **NoSQL:** Flexible documents/key-value/wide-column, effortless horizontal sharding (caches, logs, catalogs, feeds).\n"
            "- **CAP Theorem:** Under a network partition (**P**), pick **C** (reject stale reads) or **A** (serve possibly stale reads)."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Distributed Storage Trade-offs",
        "tags": ["dbms", "system-design"],
        "xp_reward": 100,
    },
    {
        "id": "dbms_007",
        "title": "Clustered vs Non-Clustered Index",
        "category": "Core CS",
        "sub_category": "DBMS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Microsoft", "Oracle", "Amazon"],
        "concept_background": (
            "A Clustered Index physically orders the table rows themselves on disk (so there can be only 1 per table), while a Non-Clustered Index stores sorted pointers back to the heap/clustered key."
        ),
        "description": "Explain the difference between Clustered and Non-Clustered Indexes. Why can a table have only one Clustered Index?",
        "expected_keywords": ["physical order", "leaf", "pointer", "one", "multiple", "primary key", "lookup"],
        "hints": [
            "Think about a dictionary (sorted physically by word = clustered) vs a textbook's back-of-book index (sorted keywords pointing to page numbers = non-clustered).",
            "A table's data rows can only be physically stored in one sorted order on disk.",
            "Non-clustered indexes may need an extra bookmark lookup unless it's a covering index."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Clustered Index (1 per table):** Determines physical storage order of actual data pages (usually Primary Key). Range scans are super fast.\n"
            "- **Non-Clustered Index (many per table):** Separate B+ Tree containing indexed column(s) + pointer/PK to actual row."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Storage Engine Internals",
        "tags": ["indexing", "dbms"],
        "xp_reward": 100,
    },
    {
        "id": "os_005",
        "title": "Banker's Algorithm & Deadlock Avoidance",
        "category": "Core CS",
        "sub_category": "OS",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Qualcomm", "Cisco", "TCS", "Oracle"],
        "concept_background": (
            "Deadlock Avoidance (Banker's Algorithm) checks before granting a resource whether at least one Safe Sequence exists where every process can still finish without deadlocking."
        ),
        "description": "Distinguish Deadlock Prevention, Deadlock Avoidance (Banker's Algorithm), and Deadlock Detection/Recovery.",
        "expected_keywords": ["safe state", "Banker", "Coffman", "a priori", "allocation", "need", "rollback"],
        "hints": [
            "Prevention breaks one of the 4 Coffman rules structurally.",
            "Avoidance requires knowing each process's maximum future resource need upfront.",
            "Detection lets deadlocks occur, finds cycles in resource-allocation graph, and kills/rolls back a victim."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Prevention:** Statically disallow one Coffman condition (e.g., global lock ordering breaks circular wait).\n"
            "- **Avoidance (Banker's Algo):** Dynamically simulate granting a request; allow only if remaining resources keep the system in a **Safe State**.\n"
            "- **Detection & Recovery:** Periodically scan wait-for graphs for cycles and preempt/abort a process."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Resource Safety",
        "tags": ["os", "deadlock"],
        "xp_reward": 100,
    },
    {
        "id": "os_006",
        "title": "Internal vs External Fragmentation",
        "category": "Core CS",
        "sub_category": "OS",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Qualcomm"],
        "concept_background": (
            "Paging uses fixed-size frames so every free frame fits any page (eliminating external fragmentation), though the final page of a process may leave unused bytes inside its frame (internal fragmentation)."
        ),
        "description": "Which statement accurately describes Paging vs Variable Segmentation regarding memory fragmentation?",
        "options": [
            "A) Paging suffers from External Fragmentation; Segmentation suffers from Internal Fragmentation",
            "B) Paging eliminates External Fragmentation (may have minor Internal Fragmentation); Segmentation suffers from External Fragmentation",
            "C) Both eliminate all fragmentation",
            "D) Segmentation requires equal-sized blocks",
        ],
        "correct_option": "B) Paging eliminates External Fragmentation (may have minor Internal Fragmentation); Segmentation suffers from External Fragmentation",
        "hints": [
            "Fixed frames can be allocated non-contiguously anywhere in RAM.",
            "Variable-sized segments leave small scattered gaps between segments -> External Fragmentation.",
            "Last page of a process averages half a page wasted -> Internal Fragmentation."
        ],
        "solution_code": "",
        "solution_explanation": "**B** is true: Paging eliminates external fragmentation via fixed-size frames, leaving only minor internal fragmentation in the last page.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Memory Allocation",
        "tags": ["os", "paging"],
        "xp_reward": 50,
    },
    {
        "id": "cn_005",
        "title": "Subnetting & CIDR Notation (/26)",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Cisco", "Juniper", "Amazon", "TCS"],
        "concept_background": (
            "In IPv4 (`32` bits), `/N` fixes `N` network bits and leaves `32 - N` host bits. Usable hosts per subnet = `2^(32 - N) - 2` (subtracting network and broadcast addresses)."
        ),
        "description": "How many usable host IP addresses are available in the IPv4 subnet `192.168.10.0/26`?",
        "options": [
            "A) 64 usable hosts",
            "B) 62 usable hosts",
            "C) 30 usable hosts",
            "D) 126 usable hosts",
        ],
        "correct_option": "B) 62 usable hosts",
        "hints": [
            "Host bits = 32 - 26 = 6 bits.",
            "Total addresses in block = 2^6 = 64.",
            "Subtract 2 reserved addresses (network ID .0 and broadcast .63) -> 62!"
        ],
        "solution_code": "",
        "solution_explanation": "**B) 62 usable hosts**: `32 - 26 = 6` host bits -> `2^6 - 2 = 64 - 2 = 62` usable IPs (`.1` through `.62`).",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "IPv4 CIDR Math",
        "tags": ["cn", "subnetting"],
        "xp_reward": 100,
    },
    {
        "id": "cn_006",
        "title": "ARP, NAT & DHCP Roles",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Cisco", "Amazon", "Infosys"],
        "concept_background": (
            "Local networks rely on DHCP for automatic IP leases, ARP to map IPs to hardware MAC addresses inside a LAN, and NAT on routers to share one public IPv4 across private devices."
        ),
        "description": "Briefly explain what DHCP, ARP, and NAT each do when your laptop connects to Wi-Fi and browses the internet.",
        "expected_keywords": ["DHCP", "IP", "ARP", "MAC", "NAT", "private", "public"],
        "hints": [
            "DHCP = assigns private IP (DORA: Discover, Offer, Request, Ack).",
            "ARP = resolves local gateway IP -> MAC address.",
            "NAT = router translates private LAN IP:port <-> public WAN IP:port."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **DHCP:** Automatically assigns your device an IP, subnet mask, gateway, and DNS server.\n"
            "- **ARP:** Broadcasts on LAN to resolve an IP (e.g., default gateway) into its Layer-2 **MAC address**.\n"
            "- **NAT:** Router rewrites private LAN IPs (`192.168.x.x`) to its shared public IPv4 address for internet traffic."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "LAN-to-WAN Protocols",
        "tags": ["cn", "dns"],
        "xp_reward": 100,
    },
    {
        "id": "cn_007",
        "title": "HTTP Methods: PUT vs PATCH & Idempotency",
        "category": "Core CS",
        "sub_category": "CN",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["Amazon", "Atlassian", "Razorpay"],
        "concept_background": (
            "An HTTP method is idempotent if repeating the exact same request N times produces the same server state as sending it once (GET, PUT, DELETE are idempotent; POST is not)."
        ),
        "description": "Which statement about REST HTTP methods is accurate?",
        "options": [
            "A) POST is idempotent; PUT is not idempotent",
            "B) PUT replaces the full resource (idempotent); PATCH applies partial updates",
            "C) GET should modify server state when query params change",
            "D) Status code 401 means Server Crash",
        ],
        "correct_option": "B) PUT replaces the full resource (idempotent); PATCH applies partial updates",
        "hints": [
            "Calling POST /orders twice creates 2 orders (not idempotent).",
            "Calling PUT /users/5 twice sets user 5 to the exact same state (idempotent).",
            "PATCH sends only changed fields."
        ],
        "solution_code": "",
        "solution_explanation": "**B** is right: `PUT` replaces the target resource idempotently, `PATCH` updates partial fields, and `POST` creates new resources non-idempotently.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "REST API Semantics",
        "tags": ["http", "cn"],
        "xp_reward": 50,
    },

    # =========================================================================
    # PYTHON + C/C++ + JAVA LANGUAGE INTERNALS (9 questions)
    # =========================================================================
    {
        "id": "py_008",
        "title": "Python `==` vs `is` (Integer Interning Trap)",
        "category": "Python",
        "sub_category": "Python Internals",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Infosys", "TCS", "Zoho", "Amazon"],
        "concept_background": (
            "`==` compares value equality (`__eq__`), whereas `is` compares memory identity (`id(a) == id(b)`). CPython pre-caches small integers `[-5, 256]`."
        ),
        "description": (
            "What prints in CPython?\n\n"
            "```python\n"
            "a = 256; b = 256\n"
            "x = 1000; y = int('1000')\n"
            "print(a is b, x is y, x == y)\n"
            "```"
        ),
        "options": [
            "A) True True True",
            "B) True False True",
            "C) False False True",
            "D) True False False",
        ],
        "correct_option": "B) True False True",
        "hints": [
            "CPython interns small ints -5 to 256 so `256` points to the same cached object.",
            "`int('1000')` allocates a new runtime int object at a different memory address than literal `1000`.",
            "`is` checks identity, `==` checks numerical equality."
        ],
        "solution_code": "",
        "solution_explanation": "**B) True False True**. Never use `is` to compare numbers or strings; reserve `is` strictly for `None` / singletons.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Identity vs Equality",
        "tags": ["python-internals", "pitfalls"],
        "xp_reward": 100,
    },
    {
        "id": "py_009",
        "title": "Python Context Manager (`with` Statement)",
        "category": "Python",
        "sub_category": "Python Internals",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Atlassian"],
        "concept_background": (
            "Context managers guarantee resource cleanup (closing files, releasing locks) even if exceptions occur, via `__enter__` and `__exit__` methods."
        ),
        "description": (
            "Implement a custom context manager class `ManagedResource` that prints/records `'open'` in `__enter__` "
            "and `'close'` in `__exit__` even when an exception happens inside the `with` block."
        ),
        "examples": [
            {"input": "with ManagedResource() as r: ...", "output": "enter runs on entry, exit always runs on block exit"},
        ],
        "constraints": ["Implement __enter__ and __exit__(self, exc_type, exc_val, exc_tb)"],
        "starter_code": (
            "class ManagedResource:\n"
            "    def __init__(self):\n"
            "        self.events = []\n\n"
            "    def __enter__(self):\n"
            "        pass\n\n"
            "    def __exit__(self, exc_type, exc_val, exc_tb):\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "`__enter__(self)` runs at `with ... as r:` and returns the resource object (`self`).",
            "`__exit__(self, exc_type, exc_val, exc_tb)` runs on normal exit OR exception.",
            "Return `False` (or None) from `__exit__` so exceptions propagate rather than being silently swallowed."
        ],
        "solution_code": (
            "class ManagedResource:\n"
            "    def __init__(self):\n"
            "        self.events = []\n\n"
            "    def __enter__(self):\n"
            "        self.events.append('open')\n"
            "        return self\n\n"
            "    def __exit__(self, exc_type, exc_val, exc_tb):\n"
            "        self.events.append('close')\n"
            "        return False\n"
        ),
        "solution_explanation": "Returning `self` from `__enter__` binds the `as` variable, and `__exit__` cleans up deterministically.",
        "time_complexity": "O(1)",
        "space_complexity": "O(1)",
        "pattern": "RAII / Context Manager",
        "tags": ["python-internals", "oop"],
        "xp_reward": 100,
    },
    {
        "id": "lang_001",
        "title": "C/C++ Pointers & Undefined Post-Increment Trap",
        "category": "C/Java",
        "sub_category": "C/C++ Pointers & Memory",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Qualcomm", "Cisco"],
        "concept_background": (
            "Pointer arithmetic scales by `sizeof(*ptr)`: incrementing `int *p` advances by 4 bytes (next int). Meanwhile, modifying a variable twice without a sequence point (`i++ + ++i`) is undefined behavior in C/C++."
        ),
        "description": (
            "In C, given `int arr[] = {10, 20, 30, 40}; int *p = arr;`, what does `*(p + 2)` evaluate to, and what is `(char *)(p + 1) - (char *)p`?"
        ),
        "options": [
            "A) 20 and 1",
            "B) 30 and 4 (assuming 4-byte int)",
            "C) 30 and 1",
            "D) Compile error",
        ],
        "correct_option": "B) 30 and 4 (assuming 4-byte int)",
        "hints": [
            "`p + 2` skips 2 `int` elements -> `arr[2] = 30`.",
            "Pointer subtraction yields element count of the pointer's type.",
            "Casting to `char*` (1 byte each) shows the raw byte stride of 1 `int` = `sizeof(int)` = 4."
        ],
        "solution_code": "",
        "solution_explanation": "**B) 30 and 4**: `*(p + 2)` accesses `arr[2] = 30`, and casting pointers to `char*` measures byte distance (`sizeof(int) = 4`).",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Pointer Arithmetic",
        "tags": ["c-cpp", "pointers", "memory"],
        "xp_reward": 100,
    },
    {
        "id": "lang_002",
        "title": "C++ Virtual Functions, vtable & Diamond Problem",
        "category": "C/Java",
        "sub_category": "C++ Internals",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Qualcomm", "Adobe", "Microsoft", "Samsung"],
        "concept_background": (
            "Marking a base method `virtual` creates a per-class `vtable` of function pointers and embeds a `vptr` in each object so runtime polymorphism dispatches to the derived override."
        ),
        "description": "How do `virtual` functions enable runtime polymorphism in C++ (`vtable`/`vptr`), and how does `virtual` inheritance solve the Diamond Problem?",
        "expected_keywords": ["vtable", "vptr", "runtime", "dynamic dispatch", "diamond", "virtual inheritance", "virtual destructor"],
        "hints": [
            "Contrast compile-time static binding vs vtable dynamic dispatch.",
            "In diamond inheritance `D -> B, C -> A`, virtual inheritance ensures D holds only ONE shared `A` subobject.",
            "Also mention why base classes with virtual methods need a `virtual` destructor!"
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **vtable & vptr:** Each polymorphic class has a `vtable` of method addresses; each instance stores a hidden `vptr` pointing to its concrete class's `vtable`, resolving `Base* ptr = new Derived()` at runtime.\n"
            "- **Diamond Problem:** Inheriting `class B : virtual public A` and `C : virtual public A` prevents duplicate `A` copies inside `D`."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Runtime Dispatch (vtable)",
        "tags": ["c-cpp", "oop"],
        "xp_reward": 100,
    },
    {
        "id": "lang_003",
        "title": "C Memory Layout: Stack vs Heap & Dangling Pointers",
        "category": "C/Java",
        "sub_category": "C/C++ Memory",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Wipro", "Cisco", "Embedded"],
        "concept_background": (
            "Local variables live on the Call Stack and automatically pop when a function returns. Returning the address of a local stack variable leaves a dangling pointer!"
        ),
        "description": "What bug occurs when a C function returns `&x` where `int x = 10;` is a local non-static variable inside that function?",
        "options": [
            "A) Memory Leak",
            "B) Dangling Pointer (points to freed stack frame)",
            "C) Stack Overflow",
            "D) Null Pointer Dereference",
        ],
        "correct_option": "B) Dangling Pointer (points to freed stack frame)",
        "hints": [
            "`x` lives on the stack and vanishes as soon as the function returns.",
            "The returned pointer still holds that stale stack address.",
            "Fix by allocating on the Heap (`malloc`) or using `static` if appropriate."
        ],
        "solution_code": "",
        "solution_explanation": "**B) Dangling Pointer**: `x`'s stack frame is reclaimed on return, so dereferencing `&x` accesses invalid stack memory.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Stack Lifetime",
        "tags": ["c-cpp", "memory"],
        "xp_reward": 50,
    },
    {
        "id": "lang_004",
        "title": "Java String Pool & `==` vs `.equals()`",
        "category": "C/Java",
        "sub_category": "Java Internals",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Wipro", "Amazon"],
        "concept_background": (
            "Java interns string literals in the String Constant Pool so identical literals share one reference, whereas `new String(...)` allocates a distinct Heap object."
        ),
        "description": (
            "In Java:\n"
            "`String s1 = \"Prep\"; String s2 = \"Prep\"; String s3 = new String(\"Prep\");`\n"
            "What does `(s1 == s2) + \" \" + (s1 == s3) + \" \" + s1.equals(s3)` print?"
        ),
        "options": [
            "A) true true true",
            "B) true false true",
            "C) false false true",
            "D) true false false",
        ],
        "correct_option": "B) true false true",
        "hints": [
            "`==` compares object references; `.equals()` compares character contents.",
            "`s1` and `s2` point to the same String Pool entry.",
            "`new String(\"Prep\")` forces a separate heap object."
        ],
        "solution_code": "",
        "solution_explanation": "**B) true false true**: `s1 == s2` is true (shared String Pool), `s1 == s3` is false (new Heap object), and `s1.equals(s3)` is true (identical text).",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "JVM String Pool",
        "tags": ["java", "memory"],
        "xp_reward": 50,
    },
    {
        "id": "lang_005",
        "title": "Java HashMap Internals & `equals()`/`hashCode()` Contract",
        "category": "C/Java",
        "sub_category": "Java Internals",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Flipkart", "Oracle", "Morgan Stanley"],
        "concept_background": (
            "Java's `HashMap` resolves bucket collisions with a linked list—and since Java 8 converts buckets exceeding threshold 8 into a Red-Black Tree for O(log n) worst-case lookups."
        ),
        "description": "Explain how Java `HashMap` handles collisions (including Java 8 treeification) and why overriding `equals()` MUST also override `hashCode()`.",
        "expected_keywords": ["bucket", "hashCode", "equals", "linked list", "Red-Black Tree", "8", "O(log n)", "contract"],
        "hints": [
            "First `hashCode()` picks the bucket; then `equals()` finds the key inside that bucket.",
            "If two equal objects had different hashCodes, `map.get(k)` would check the wrong bucket and return null!",
            "Since Java 8, buckets with >8 entries (when capacity >= 64) treeify into balanced Red-Black Trees."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **Collisions:** Buckets store linked nodes; in Java 8+, once a bucket exceeds 8 nodes (table size >= 64), it converts to a **Red-Black Tree** (O(n) -> O(log n)).\n"
            "2. **Contract:** Equal objects (`a.equals(b)`) MUST share identical `hashCode()`, otherwise `get()` searches the wrong bucket."
        ),
        "time_complexity": "O(1) avg, O(log n) worst",
        "space_complexity": "O(n)",
        "pattern": "Java Collections Internals",
        "tags": ["java", "hash-map"],
        "xp_reward": 100,
    },
    {
        "id": "lang_006",
        "title": "Java `final` vs `finally` vs `finalize`",
        "category": "C/Java",
        "sub_category": "Java Basics",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Accenture"],
        "concept_background": (
            "Three similar-sounding Java keywords serve completely unrelated roles: immutability/inheritance locking (`final`), guaranteed exception cleanup (`finally`), and deprecated GC hook (`finalize`)."
        ),
        "description": "Which statement correctly distinguishes `final`, `finally`, and `finalize` in Java?",
        "options": [
            "A) `final` is an exception block; `finally` prevents inheritance; `finalize` closes loops",
            "B) `final` restricts variables/methods/classes; `finally` always runs after try/catch; `finalize()` is invoked by GC before object destruction",
            "C) `finally` executes only when no exception is thrown",
            "D) `final` forces garbage collection immediately",
        ],
        "correct_option": "B) `final` restricts variables/methods/classes; `finally` always runs after try/catch; `finalize()` is invoked by GC before object destruction",
        "hints": [
            "`final class` cannot be extended; `final var` cannot be reassigned.",
            "`finally` executes even if `try` throws or returns (unless JVM exits via `System.exit`).",
            "`finalize()` was deprecated in Java 9."
        ],
        "solution_code": "",
        "solution_explanation": "**B**: `final` enforces immutability/no-override, `finally` guarantees cleanup after `try/catch`, and `finalize()` is the legacy GC hook.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Java Keyword Semantics",
        "tags": ["java"],
        "xp_reward": 50,
    },

    # =========================================================================
    # OOP & LLD EXTENDED (4 questions)
    # =========================================================================
    {
        "id": "oop_004",
        "title": "Composition vs Inheritance & Design Patterns",
        "category": "OOP",
        "sub_category": "OOP Design",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Microsoft", "Atlassian", "Flipkart"],
        "concept_background": (
            "\"Favor composition over inheritance\" avoids fragile base-class coupling: instead of rigidly inheriting (`is-a`), classes compose interchangeable helper behaviors (`has-a`, e.g., Strategy pattern)."
        ),
        "description": "Explain Composition (`has-a`) vs Inheritance (`is-a`) with an example, and explain how the Strategy or Observer pattern uses composition.",
        "expected_keywords": ["is-a", "has-a", "coupling", "Strategy", "Observer", "flexible", "runtime"],
        "hints": [
            "Compare `Car extends Engine` (bad!) vs `Car has an Engine` (composition).",
            "With Composition, behaviors like `PaymentStrategy` or `PricingStrategy` can be swapped at runtime.",
            "Observer pattern maintains a list of subscriber objects (`has-a`) and notifies them on state changes."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **Inheritance (`is-a`):** Tightly couples subclass to parent internals and is static at compile time.\n"
            "- **Composition (`has-a`):** Delegates work to injected interface objects (e.g., `Checkout` composes a `PaymentStrategy` like UPI/Card), allowing runtime swapping and cleaner unit testing."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Composition / Strategy / Observer",
        "tags": ["oop", "design-patterns"],
        "xp_reward": 100,
    },
    {
        "id": "lld_004",
        "title": "Design a URL Shortener (TinyURL)",
        "category": "LLD",
        "sub_category": "System Design",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Google", "Amazon", "Meta", "Flipkart"],
        "concept_background": (
            "URL shorteners encode unique 64-bit IDs or hashes into Base62 (`0-9a-zA-Z`, giving 62^7 = 3.5 trillion short codes) and put an in-memory Cache (Redis) in front of the DB for fast 301/302 redirects."
        ),
        "description": "Design a URL Shortener (like TinyURL): cover short-code generation (Base62 vs MD5 collision handling), DB schema, read caching, and 301 vs 302 HTTP redirects.",
        "expected_keywords": ["Base62", "hash", "collision", "Redis", "cache", "301", "302", "index", "rate limit"],
        "hints": [
            "Why Base62? 7 chars of [a-zA-Z0-9] = 62^7 ≈ 3.5 trillion unique URLs.",
            "301 (Permanent: browser caches, skips analytics) vs 302 (Temporary: hits your server for click analytics).",
            "Read-heavy (100:1 read:write) -> put Redis LRU cache in front of DB indexed on `short_code`."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **Code Generation:** Auto-increment/Snowflake counter encoded in **Base62** (zero collisions), or hash prefix + collision check.\n"
            "2. **Storage & Cache:** Table `(short_code PK, long_url, created_at, clicks)` + **Redis cache** for hot links.\n"
            "3. **Redirects:** `302 Found` if tracking click analytics; `301 Moved Permanently` to minimize server hits."
        ),
        "time_complexity": "O(1) redirect",
        "space_complexity": "O(URLs)",
        "pattern": "Base62 + Read-Through Cache",
        "tags": ["lld", "system-design"],
        "xp_reward": 200,
    },

    # =========================================================================
    # STAGE 1: QUANTITATIVE & LOGICAL APTITUDE (7 questions)
    # =========================================================================
    {
        "id": "apt_001",
        "title": "Time, Speed & Relative Train Crossing",
        "category": "Aptitude",
        "sub_category": "Time, Speed & Distance",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Wipro", "Accenture"],
        "concept_background": (
            "When two trains travel in opposite directions, their relative speed is `v1 + v2`, and total distance to clear each other is `L1 + L2`. Multiply km/h by `5/18` to convert to m/s."
        ),
        "description": "Two trains of lengths 140m and 160m run in opposite directions at 60 km/h and 48 km/h. How many seconds do they take to completely cross each other?",
        "options": [
            "A) 8 seconds",
            "B) 10 seconds",
            "C) 12 seconds",
            "D) 15 seconds",
        ],
        "correct_option": "B) 10 seconds",
        "hints": [
            "Total distance = 140 + 160 = 300 meters.",
            "Relative speed (opposite directions) = 60 + 48 = 108 km/h.",
            "Convert 108 km/h to m/s: 108 * (5/18) = 30 m/s -> 300 / 30 = 10s."
        ],
        "solution_code": "",
        "solution_explanation": "**B) 10 seconds**: Relative speed = `(60 + 48) * 5/18 = 30 m/s`. Total distance = `140 + 160 = 300 m`. Time = `300 / 30 = 10 s`.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Relative Speed",
        "tags": ["aptitude", "math"],
        "xp_reward": 50,
    },
    {
        "id": "apt_002",
        "title": "Probability: At Least One Head / Dice Sum",
        "category": "Aptitude",
        "sub_category": "Probability",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Goldman Sachs", "Infosys", "Cognizant"],
        "concept_background": (
            "Complementary counting (`1 - P(none)`) simplifies 'at least one' probability problems dramatically."
        ),
        "description": "Two fair six-sided dice are rolled together. What is the probability that the sum is at least 10?",
        "options": [
            "A) 1/6",
            "B) 1/9",
            "C) 1/12",
            "D) 5/36",
        ],
        "correct_option": "A) 1/6",
        "hints": [
            "Total sample space = 6 x 6 = 36 outcomes.",
            "List pairs summing to 10, 11, or 12.",
            "Sum 10: (4,6),(5,5),(6,4) [3]; Sum 11: (5,6),(6,5) [2]; Sum 12: (6,6) [1] -> 6/36 = 1/6."
        ],
        "solution_code": "",
        "solution_explanation": "**A) 1/6**: Favorable outcomes are `(4,6), (5,5), (6,4), (5,6), (6,5), (6,6)` = 6 out of 36 = `1/6`.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Sample Space Counting",
        "tags": ["aptitude", "probability"],
        "xp_reward": 50,
    },
    {
        "id": "apt_003",
        "title": "Time & Work (Pipes & Efficiency)",
        "category": "Aptitude",
        "sub_category": "Time & Work",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["TCS", "Wipro", "Infosys", "Capgemini"],
        "concept_background": (
            "Using the LCM of individual times as total work units turns fractional rates (`1/A + 1/B`) into fast mental integer addition."
        ),
        "description": "A can complete a task in 12 days and B in 18 days. They work together for 4 days, then A leaves. How many more days will B alone take to finish the remaining work?",
        "options": [
            "A) 6 days",
            "B) 8 days",
            "C) 10 days",
            "D) 9 days",
        ],
        "correct_option": "B) 8 days",
        "hints": [
            "Assume Total Work = LCM(12, 18) = 36 units.",
            "A does 3 units/day; B does 2 units/day -> together 5 units/day.",
            "In 4 days they do 20 units; remaining = 16 units; B finishes in 16 / 2 = 8 days!"
        ],
        "solution_code": "",
        "solution_explanation": "**B) 8 days**: Total work = 36 units (A=3/day, B=2/day). 4 days together = 20 units. Remaining 16 units / 2 units per day = 8 days.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "LCM Work Units",
        "tags": ["aptitude", "math"],
        "xp_reward": 100,
    },
    {
        "id": "apt_004",
        "title": "Permutations & Combinations (Vowels Together)",
        "category": "Aptitude",
        "sub_category": "Combinatorics",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Amazon"],
        "concept_background": (
            "When a group of items must stay together, tie them into 1 super-block, permute the blocks, then multiply by internal permutations of the tied group (dividing by factorials of identical letters)."
        ),
        "description": "In how many distinct ways can the letters of the word `PLACEMENT` be arranged such that all vowels always stay together?",
        "options": [
            "A) 15,120",
            "B) 30,240",
            "C) 7,560",
            "D) 60,480",
        ],
        "correct_option": "A) 15,120",
        "hints": [
            "Letters in PLACEMENT (9): vowels = {A, E, E} (3, with E repeated twice); consonants = {P, L, C, M, N, T} (6 distinct).",
            "Treat {A, E, E} as 1 block -> 6 + 1 = 7 items arranged in 7! = 5040 ways.",
            "Internal arrangements of {A, E, E} = 3! / 2! = 3 -> 5040 * 3 = 15,120."
        ],
        "solution_code": "",
        "solution_explanation": "**A) 15,120**: 6 consonants + 1 vowel block = `7! = 5040`. Vowels `(A, E, E)` arrange internally in `3!/2! = 3` ways. Total = `5040 * 3 = 15,120`.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Tie-Method Combinatorics",
        "tags": ["aptitude", "combinatorics"],
        "xp_reward": 100,
    },
    {
        "id": "apt_005",
        "title": "Number Theory: Last Digit of 7^2026",
        "category": "Aptitude",
        "sub_category": "Number Theory & Cyclicity",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["TCS", "Goldman Sachs", "Infosys"],
        "concept_background": (
            "Last digits of powers repeat every 4 steps (`mod 4` cyclicity): `7^1=7, 7^2=9, 7^3=3, 7^4=1`, then repeats."
        ),
        "description": "What is the units (last) digit of `7^2026`?",
        "options": [
            "A) 1",
            "B) 3",
            "C) 7",
            "D) 9",
        ],
        "correct_option": "D) 9",
        "hints": [
            "Look at the units digits of 7^1, 7^2, 7^3, 7^4: 7, 9, 3, 1.",
            "Find `2026 % 4`.",
            "2026 = 4 * 506 + 2 -> remainder 2 -> matches 7^2 -> 9."
        ],
        "solution_code": "",
        "solution_explanation": "**D) 9**: Units digits of powers of 7 cycle every 4 (`7, 9, 3, 1`). Since `2026 mod 4 = 2`, the last digit matches `7^2 = 49` -> `9`.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Modular Cyclicity",
        "tags": ["aptitude", "math"],
        "xp_reward": 100,
    },
    {
        "id": "apt_006",
        "title": "Percentages & Successive Discount Trap",
        "category": "Aptitude",
        "sub_category": "Profit, Loss & Percentages",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Wipro", "Accenture"],
        "concept_background": (
            "Successive percentage changes `a%` and `b%` combine via `a + b + (a * b) / 100`, NEVER simple addition!"
        ),
        "description": "A store marks up an item by 40% above cost price and then gives a 25% discount. What is the net profit or loss percentage?",
        "options": [
            "A) 15% profit",
            "B) 5% profit",
            "C) 5% loss",
            "D) No profit, no loss",
        ],
        "correct_option": "B) 5% profit",
        "hints": [
            "Assume Cost Price = 100.",
            "Marked Price = 140. Apply 25% discount (i.e. pay 75% of 140).",
            "140 * 0.75 = 105 -> 5% profit (or formula: +40 - 25 - (40*25)/100 = +5%)."
        ],
        "solution_code": "",
        "solution_explanation": "**B) 5% profit**: `100 -> 140 -> 140 * 0.75 = 105`, which is a net **5% profit**.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Successive Percentage",
        "tags": ["aptitude", "math"],
        "xp_reward": 50,
    },
    {
        "id": "apt_007",
        "title": "Logical Reasoning: Syllogisms & Deduction",
        "category": "Aptitude",
        "sub_category": "Verbal & Logical Deduction",
        "difficulty": "Easy",
        "question_type": "mcq",
        "companies": ["TCS", "Infosys", "Capgemini", "Cognizant"],
        "concept_background": (
            "In syllogisms, draw Venn diagrams covering ALL valid interpretations; a conclusion is strictly true ONLY if it holds in every single valid diagram."
        ),
        "description": (
            "Statements: (1) All coders are problem-solvers. (2) Some problem-solvers are gamers.\n"
            "Conclusions: I. Some coders are gamers.  II. Some problem-solvers are coders."
        ),
        "options": [
            "A) Only Conclusion I follows",
            "B) Only Conclusion II follows",
            "C) Both I and II follow",
            "D) Neither I nor II follows",
        ],
        "correct_option": "B) Only Conclusion II follows",
        "hints": [
            "Draw Coders completely inside Problem-Solvers.",
            "Gamers can overlap Problem-Solvers completely outside the Coders circle -> I doesn't necessarily follow.",
            "Since all Coders are Problem-Solvers (and Coders exist), II ('Some problem-solvers are coders') always follows!"
        ],
        "solution_code": "",
        "solution_explanation": "**B) Only Conclusion II follows**: Coders sit inside Problem-Solvers (so some Problem-Solvers are Coders), whereas Gamers might overlap Problem-Solvers without touching Coders.",
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Venn Syllogism",
        "tags": ["aptitude", "logic"],
        "xp_reward": 50,
    },

    # =========================================================================
    # STAGE 4: PERSONAL / HR & RESUME PROJECT DEEP-DIVE (6 questions)
    # =========================================================================
    {
        "id": "hr_001",
        "title": "Project Deep-Dive: Architecture & Tech Stack Trade-offs",
        "category": "HR & Projects",
        "sub_category": "Project Architecture",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Flipkart", "Microsoft", "TCS"],
        "concept_background": (
            "Interviewers judge engineering maturity by whether you can justify WHY you picked your database, framework, or architecture—not just listing buzzwords."
        ),
        "description": (
            "Practice answering: 'Explain the end-to-end architecture of your main resume project. "
            "Why did you pick your database and backend stack over alternatives, and what was your exact contribution?'"
        ),
        "expected_keywords": ["architecture", "database", "API", "why", "trade-off", "alternative", "authentication", "module"],
        "hints": [
            "Structure in 4 parts: Problem solved -> Data flow (Client -> API -> DB) -> Why this DB/stack -> Your specific ownership.",
            "Explicitly mention at least one alternative you considered and rejected (e.g., SQL vs NoSQL, REST vs GraphQL).",
            "Mention concrete metrics or edge cases you handled."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**Winning Structure:**\n"
            "1. **1-Line Summary:** Who uses it and what core problem it solves.\n"
            "2. **Data Flow:** Frontend -> Auth/Middleware -> API endpoints -> DB schema/indexes.\n"
            "3. **Tech Justification:** e.g., 'Used PostgreSQL because relationships and transactions mattered more than schemaless flexibility.'\n"
            "4. **Your Ownership:** Exact modules you built + measurable impact."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Architecture Justification",
        "tags": ["hr-projects", "system-design"],
        "xp_reward": 100,
    },
    {
        "id": "hr_002",
        "title": "Scaling Your Project: 10x Concurrent Users Bottleneck",
        "category": "HR & Projects",
        "sub_category": "Performance & Security",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Amazon", "Google", "Razorpay", "Swiggy"],
        "concept_background": (
            "When traffic spikes 10x, database queries and unauthenticated/uncached hot endpoints usually saturate first—solved with indexing, Redis caching, connection pooling, pagination, and rate limiting."
        ),
        "description": (
            "Suppose 10,000 concurrent users hit your project's API tomorrow. What breaks first, and how would you scale & secure it "
            "(covering DB indexing, caching, concurrency, and JWT/XSS/SQLi security)?"
        ),
        "expected_keywords": ["index", "cache", "Redis", "connection pool", "rate limit", "JWT", "SQL injection", "pagination"],
        "hints": [
            "Address 3 pillars: Bottleneck identification -> Scaling fixes -> Security hardening.",
            "Scaling: DB indexes on queried columns, Redis cache for hot reads, connection pooling, async queues for heavy jobs.",
            "Security: Parameterized queries (prevent SQLi), hashed passwords (bcrypt/Argon2), JWT expiry + rate limiting."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **What breaks first:** Unindexed DB full-table scans & DB connection exhaustion.\n"
            "2. **Scaling:** Add composite DB indexes, Redis read-through caching, cursor pagination, and background workers for slow tasks.\n"
            "3. **Security:** Parameterized SQL (ORM), bcrypt password hashing, JWT validation + rate limiting + CORS restrictions."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Production Hardening",
        "tags": ["hr-projects", "system-design", "security"],
        "xp_reward": 200,
    },
    {
        "id": "hr_003",
        "title": "Hardest Bug You Debugged (STAR Method)",
        "category": "HR & Projects",
        "sub_category": "Behavioral / Engineering",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Amazon", "Google", "Microsoft", "Atlassian"],
        "concept_background": (
            "The STAR framework (Situation, Task, Action, Result) turns vague stories into crisp, high-signal engineering answers demonstrating systematic root-cause debugging."
        ),
        "description": (
            "Draft your answer using STAR for: 'Tell me about the hardest bug you faced in a project and how you systematically tracked it down and fixed it.'"
        ),
        "expected_keywords": ["Situation", "Task", "Action", "Result", "root cause", "logs", "reproduce", "fix"],
        "hints": [
            "Situation & Task (20%): Set context quickly—what broke and why it mattered.",
            "Action (60%): Show how you reproduced it, isolated layers (logs, network tab, debugger, profiler), and found root cause.",
            "Result (20%): Quantify impact + state what safeguard/test you added so it never recurs."
        ],
        "solution_code": "",
        "solution_explanation": (
            "- **S/T:** Brief bug symptom and impact.\n"
            "- **A:** Step-by-step elimination (checked logs -> reproduced locally -> isolated race condition / N+1 query / stale state -> implemented fix + regression test).\n"
            "- **R:** Latency/error rate drop + preventive habit learned."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "STAR Behavioral",
        "tags": ["hr-projects", "behavioral"],
        "xp_reward": 100,
    },
    {
        "id": "hr_004",
        "title": "Team Conflict & Disagreement Resolution",
        "category": "HR & Projects",
        "sub_category": "Behavioral / HR",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["Amazon", "Microsoft", "TCS", "Infosys"],
        "concept_background": (
            "Employers test emotional maturity: frame disagreements around objective technical data/trade-offs and shared user goals rather than ego."
        ),
        "description": (
            "Practice answering: 'Tell me about a time you disagreed with a teammate during a project or hackathon. How did you handle it?'"
        ),
        "expected_keywords": ["listen", "trade-off", "data", "prototype", "compromise", "team", "goal"],
        "hints": [
            "Never blame or badmouth your teammate.",
            "Show active listening + comparing both approaches using objective criteria (latency, deadline, complexity).",
            "End with how you aligned together and delivered the result."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **Respectful Context:** State the technical disagreement neutrally.\n"
            "2. **Objective Evaluation:** Listened to teammate's reasoning, benchmarked/listed pros & cons against deadline.\n"
            "3. **Alignment:** Agreed on the pragmatic path (or combined ideas) and delivered smoothly."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Conflict Resolution",
        "tags": ["hr-projects", "behavioral"],
        "xp_reward": 50,
    },
    {
        "id": "hr_005",
        "title": "Tell Me About Yourself & Why This Company",
        "category": "HR & Projects",
        "sub_category": "Personal Interview",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["TCS", "Infosys", "Wipro", "Amazon", "Google"],
        "concept_background": (
            "Keep 'Tell me about yourself' to 60–90 seconds following Present -> Past -> Future: your current BTech CSE background, 1–2 concrete projects/achievements, and why this specific role excites you."
        ),
        "description": (
            "Write a crisp 60-second pitch for 'Tell me about yourself' tailored to a Software Engineer role, including how you connect your projects to the company."
        ),
        "expected_keywords": ["BTech", "CSE", "project", "Python", "problem solving", "role", "impact"],
        "hints": [
            "Skip personal family history—focus on engineering identity.",
            "Highlight 1 flagship project with tech stack + measurable outcome.",
            "Close with why you want THIS engineering team/role."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**Formula (60–90s):**\n"
            "1. **Present:** Final-year BTech CSE student focused on backend/full-stack & DSA in Python.\n"
            "2. **Past Proof:** Built [Project] using [Stack] solving [Concrete Problem], plus solved X+ DSA problems.\n"
            "3. **Future Fit:** Excited to bring strong CS fundamentals and ownership to your engineering team."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "60-Second Elevator Pitch",
        "tags": ["hr-projects", "behavioral"],
        "xp_reward": 50,
    },
    {
        "id": "hr_006",
        "title": "Handling Tight Deadlines & Pressure",
        "category": "HR & Projects",
        "sub_category": "Personal Interview",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["Infosys", "Accenture", "Flipkart", "TCS"],
        "concept_background": (
            "Under tight deadlines, good engineers prioritize MVP scope ruthlessly, communicate blockers early, and deliver tested core functionality rather than half-finished extras."
        ),
        "description": "Write your response for: 'How do you handle tight deadlines or sudden requirement changes right before a project submission or demo?'",
        "expected_keywords": ["prioritize", "MVP", "break down", "communicate", "focus", "test"],
        "hints": [
            "Show calm triage: separate must-have MVP features from nice-to-haves.",
            "Mention breaking tasks into small verifiable milestones and communicating early.",
            "Include a real example from a college hackathon or semester project."
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. **Triage Scope:** Lock down core P0 flows first.\n"
            "2. **Timebox & Communicate:** Break work into checkpoints and align teammates/stakeholders early.\n"
            "3. **Deliver Cleanly:** Keep core path tested and reliable rather than shipping broken extra features."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Priority Triage",
        "tags": ["hr-projects", "behavioral"],
        "xp_reward": 50,
    },
]
