"""
Seed data for DBQuiz.
Everything the "AI tutor" says comes from this file — a hand-authored
knowledge base, looked up with SQL. No external API calls anywhere.
"""

TOPICS = [
    {
        "slug": "sql-basics",
        "name": "SQL Basics",
        "category": "sql",
        "tab_label": "A — BASICS",
        "description": "SELECT, WHERE, filtering operators, ORDER BY, and the anatomy of a query.",
        "theory_intro": (
            "SQL (Structured Query Language) is a declarative language: you describe the "
            "result you want, not the steps to get it, and the database engine works out "
            "how to fetch it. Every query starts from a small set of building blocks — "
            "SELECT to choose columns, FROM to name a table, WHERE to filter rows, ORDER BY "
            "to sort, and LIMIT to cap the result size — and the database evaluates them in "
            "a fixed logical order (roughly FROM, WHERE, SELECT, ORDER BY) regardless of the "
            "order you type them in. Understanding that evaluation order is the single "
            "biggest unlock for reasoning about more complex queries later."
        ),
    },
    {
        "slug": "joins",
        "name": "Joins",
        "category": "sql",
        "tab_label": "B — JOINS",
        "description": "Combining rows across tables: INNER, LEFT, FULL, CROSS, and self joins.",
        "theory_intro": (
            "Relational databases deliberately split data across multiple narrow tables "
            "instead of one wide one — that's what normalization is for. A join is how you "
            "put that data back together at query time, matching rows from two tables on a "
            "shared condition, almost always a foreign key equaling a primary key. The "
            "different join types — INNER, LEFT, FULL OUTER, CROSS — don't change how rows "
            "are matched; they change what happens to rows that don't find a match, which "
            "is the detail most join bugs come down to."
        ),
    },
    {
        "slug": "keys-normalization",
        "name": "Keys & Normalization",
        "category": "dbms",
        "tab_label": "C — KEYS",
        "description": "Primary/foreign/composite keys, functional dependencies, and normal forms.",
        "theory_intro": (
            "Normalization is a formal process for designing tables so that each fact is "
            "stored exactly once, driven by identifying functional dependencies — which "
            "columns are fully determined by which other columns. Keys are the mechanism "
            "that makes this enforceable: a primary key guarantees every row is uniquely "
            "identifiable, and a foreign key guarantees relationships between tables can't "
            "point at data that doesn't exist. The normal forms (1NF, 2NF, 3NF, and beyond) "
            "are a step-by-step checklist for eliminating the redundancy that causes update "
            "anomalies."
        ),
    },
    {
        "slug": "aggregation",
        "name": "Aggregation & Grouping",
        "category": "sql",
        "tab_label": "D — GROUP BY",
        "description": "COUNT, SUM, AVG, GROUP BY, HAVING, and DISTINCT aggregates.",
        "theory_intro": (
            "Aggregation collapses many rows into a summary value — a count, a total, an "
            "average — and GROUP BY controls the granularity of that summary by bucketing "
            "rows before the aggregate function runs on each bucket separately. The subtlety "
            "most learners trip over is that WHERE and HAVING look similar but operate at "
            "different stages: WHERE filters raw rows before grouping, HAVING filters the "
            "computed groups afterward, and only HAVING can reference an aggregate value."
        ),
    },
    {
        "slug": "transactions",
        "name": "Transactions & Concurrency",
        "category": "dbms",
        "tab_label": "E — ACID",
        "description": "Atomicity, isolation levels, locking, and deadlocks.",
        "theory_intro": (
            "A transaction groups multiple operations into a single all-or-nothing unit, "
            "and the ACID properties (Atomicity, Consistency, Isolation, Durability) are the "
            "formal guarantees a database makes about how that unit behaves — especially "
            "when many transactions run at once. Isolation is enforced mechanically through "
            "locking (or alternatives like timestamp ordering, covered in the DBMS "
            "Concurrency Control topic): transactions acquire locks on the data they touch, "
            "and the interplay of those locks is exactly what makes concurrent execution "
            "both safe and, occasionally, deadlocked."
        ),
    },
    {
        "slug": "subqueries",
        "name": "Subqueries & Set Operations",
        "category": "sql",
        "tab_label": "F — SUBQ",
        "description": "Scalar and correlated subqueries, IN/EXISTS, UNION/INTERSECT/EXCEPT.",
        "theory_intro": (
            "A subquery is a query nested inside another query, and SQL lets you nest them "
            "almost anywhere — in SELECT, WHERE, or FROM. What changes their behavior is "
            "whether they're independent of the outer query (run once) or correlated to it "
            "(re-run per outer row). Set operations (UNION, INTERSECT, EXCEPT) take a "
            "different approach to combining data — instead of matching rows side-by-side "
            "like a join, they treat two query results as mathematical sets and combine, "
            "intersect, or subtract them."
        ),
    },
    {
        "slug": "views-indexes",
        "name": "Views, Indexes & Optimization",
        "category": "sql",
        "tab_label": "G — INDEX",
        "description": "Views, B-tree indexes, when they don't help, and reading EXPLAIN plans.",
        "theory_intro": (
            "Views and indexes both sit on top of your base tables, but for opposite "
            "reasons: a view is about convenience and abstraction — saving a query under a "
            "name — while an index is purely about performance, letting the database locate "
            "rows without scanning the whole table. Knowing when an index actually helps "
            "(and when a function call, wildcard pattern, or low-cardinality column quietly "
            "defeats it) is what separates a query that scales from one that only worked "
            "fine on a small test dataset."
        ),
    },
    {
        "slug": "procedures-triggers",
        "name": "Stored Procedures & Triggers",
        "category": "sql",
        "tab_label": "H — PROC",
        "description": "Reusable server-side logic and automatic reactions to data changes.",
        "theory_intro": (
            "Stored procedures and triggers both move logic from the application layer into "
            "the database itself, but they're invoked differently: a procedure is called "
            "explicitly, on demand, while a trigger fires implicitly whenever a matching "
            "INSERT, UPDATE, or DELETE happens. That implicit behavior is exactly what makes "
            "triggers powerful for enforcing rules no application can forget to check — and "
            "also what makes them risky if overused, since side effects become invisible to "
            "anyone reading the application code alone."
        ),
    },
    {
        "slug": "window-functions",
        "name": "Window Functions",
        "category": "sql",
        "tab_label": "I — WINDOW",
        "description": "ROW_NUMBER, RANK, PARTITION BY, and running totals without collapsing rows.",
        "theory_intro": (
            "Window functions solve a problem GROUP BY can't: computing an aggregate-like "
            "value per row while still keeping every row in the result. The OVER() clause "
            "defines the 'window' of related rows a calculation should consider — optionally "
            "narrowed with PARTITION BY (like a per-group GROUP BY) and ordered with ORDER BY "
            "(which turns a plain aggregate into a running or ranked one). They're evaluated "
            "late in query execution, after WHERE and GROUP BY, which is why they can't be "
            "referenced directly back in a WHERE clause."
        ),
    },
    {
        "slug": "er-modeling",
        "name": "ER Modeling & Constraints",
        "category": "dbms",
        "tab_label": "J — MODEL",
        "description": "Entities, relationships, cardinality, and schema-level constraints.",
        "theory_intro": (
            "Before a single table is created, database design starts conceptually with "
            "Entity-Relationship (ER) modeling: identifying the real-world things (entities) "
            "a system needs to track and how they relate to each other, described by "
            "cardinality (1:1, 1:N, M:N). That conceptual model then gets translated into "
            "actual tables, where cardinality decisions directly dictate structure — a M:N "
            "relationship, for instance, forces the creation of a junction table that "
            "wouldn't otherwise exist. Constraints are the schema's last line of defense, "
            "rejecting data that would violate the model at write time rather than relying "
            "on the application to always get it right."
        ),
    },
    {
        "slug": "dbms-architecture",
        "name": "DBMS Architecture & Data Models",
        "category": "dbms",
        "tab_label": "K — ARCH",
        "description": "The three-schema architecture, data independence, and the relational model's alternatives.",
        "theory_intro": (
            "Zooming out from any single query, a DBMS as a whole is organized around the "
            "three-schema architecture: an internal schema for physical storage, a "
            "conceptual schema for logical structure, and external schemas for individual "
            "user views — a separation of concerns that gives rise to data independence, the "
            "ability to change one layer without breaking the others. The relational model "
            "(tables of tuples and attributes) is the dominant way to organize the "
            "conceptual layer today, but it's worth understanding what it replaced — "
            "hierarchical and network models — and what's challenging it now, in the form of "
            "NoSQL and object-oriented alternatives."
        ),
    },
    {
        "slug": "indexing-structures",
        "name": "Indexing Structures & File Organization",
        "category": "dbms",
        "tab_label": "L — FILES",
        "description": "Heap, sequential, and hashed file storage, plus B-tree and B+ tree index internals.",
        "theory_intro": (
            "Underneath every SQL query is a physical decision about how rows are actually "
            "laid out on disk — as an unordered heap, a sorted sequential file, or a hashed "
            "structure — and each organization makes a different tradeoff between insert "
            "speed, exact-match lookup speed, and range-query speed. Indexes are a separate "
            "structure built on top to speed up lookups without reorganizing the whole "
            "table, and the B+ tree — not the plain B-tree — is the structure almost every "
            "relational database actually uses, precisely because its linked leaf nodes make "
            "range scans efficient in a way hash-based structures never can."
        ),
    },
    {
        "slug": "concurrency-recovery",
        "name": "Concurrency Control & Recovery",
        "category": "dbms",
        "tab_label": "M — RECOVER",
        "description": "Two-phase locking, timestamp ordering, optimistic concurrency, and log-based recovery.",
        "theory_intro": (
            "This topic goes one level deeper than the ACID/transactions basics: it's about "
            "the actual algorithms a DBMS uses to make isolation and durability real. "
            "Concurrency control protocols — Two-Phase Locking, timestamp ordering, "
            "optimistic concurrency — are different strategies for the same goal, letting "
            "transactions run in parallel without producing a result that couldn't have "
            "happened if they'd run one at a time. Recovery is the durability half of the "
            "story: write-ahead logging means every change is journaled before it's applied, "
            "so a crash mid-transaction can always be cleanly undone or redone from the log."
        ),
    },
]

CONCEPTS = {
    "sql-basics": [
        (
            "SELECT and WHERE",
            "SELECT chooses which columns to return; WHERE filters which rows qualify, "
            "evaluated row-by-row before any grouping happens.",
            "SELECT name, price FROM products WHERE price > 100;",
        ),
        (
            "ORDER BY and LIMIT",
            "ORDER BY sorts the result set (ASC by default), and LIMIT caps how many rows "
            "come back. ORDER BY runs after WHERE, so you're sorting the filtered rows.",
            "SELECT * FROM orders ORDER BY order_date DESC LIMIT 5;",
        ),
        (
            "NULL handling",
            "NULL means 'unknown', not zero or empty. It never equals anything with '=', "
            "including another NULL — you must use IS NULL / IS NOT NULL to test for it.",
            "SELECT * FROM employees WHERE manager_id IS NULL;",
        ),
        (
            "Filtering operators: BETWEEN, IN, LIKE",
            "BETWEEN tests an inclusive range, IN checks membership against a list of "
            "values, and LIKE does pattern matching where % matches any run of characters "
            "and _ matches exactly one.",
            "SELECT * FROM products WHERE price BETWEEN 10 AND 50 AND name LIKE 'A%';",
        ),
        (
            "Aliases (AS)",
            "AS assigns a temporary name to a column or table for the duration of a query "
            "— useful for renaming computed columns or shortening long table names inside "
            "joins. A column alias defined in SELECT isn't visible to that same query's "
            "WHERE clause, because WHERE runs before column aliases are assigned; it is "
            "visible to ORDER BY, which runs later.",
            "SELECT price * 1.18 AS price_with_tax FROM products ORDER BY price_with_tax DESC;",
        ),
        (
            "Comments",
            "Two dashes (--) start a single-line comment that runs to the end of the line; "
            "/* ... */ wraps a comment across multiple lines. Comments are stripped before "
            "execution and exist purely to document intent — they have zero effect on "
            "performance or results.",
            "-- get all active users\nSELECT * FROM users WHERE active = 1;",
        ),
    ],
    "joins": [
        (
            "INNER JOIN",
            "Returns only rows that have a matching row in both tables, based on the join "
            "condition. Non-matching rows on either side are dropped entirely.",
            "SELECT o.id, c.name FROM orders o INNER JOIN customers c ON o.customer_id = c.id;",
        ),
        (
            "LEFT JOIN",
            "Keeps every row from the left table regardless of a match; unmatched columns "
            "from the right table come back as NULL. Useful for finding 'rows with no related record'.",
            "SELECT c.name, o.id FROM customers c LEFT JOIN orders o ON o.customer_id = c.id "
            "WHERE o.id IS NULL;",
        ),
        (
            "Self join",
            "A table joined to itself, typically to compare rows within the same table — "
            "for example, matching each employee to their manager, who is also a row in the "
            "employees table.",
            "SELECT e.name, m.name AS manager FROM employees e "
            "JOIN employees m ON e.manager_id = m.id;",
        ),
        (
            "FULL OUTER JOIN and CROSS JOIN",
            "FULL OUTER JOIN keeps unmatched rows from both sides, filling the missing side "
            "with NULL. CROSS JOIN pairs every row of one table with every row of the other "
            "with no condition at all, producing a Cartesian product.",
            "SELECT * FROM sizes CROSS JOIN colors;  -- every size x every color",
        ),
        (
            "NATURAL JOIN",
            "A NATURAL JOIN automatically matches rows using every column that shares the "
            "same name in both tables, without an explicit ON clause. It's concise but "
            "risky: if an unrelated column happens to share a name with a column in the "
            "other table, it silently gets pulled into the join condition too — which is "
            "why most style guides prefer explicit ON conditions instead.",
            "SELECT * FROM orders NATURAL JOIN customers;",
        ),
        (
            "The USING clause",
            "USING is a shorthand for an ON condition when the join column has the same "
            "name in both tables — it avoids repeating `table_a.col = table_b.col`, and "
            "avoids NATURAL JOIN's risk of matching on every shared column name, since you "
            "explicitly list which column(s) to join on.",
            "SELECT * FROM orders JOIN customers USING (customer_id);",
        ),
    ],
    "keys-normalization": [
        (
            "Primary vs. Foreign key",
            "A primary key uniquely identifies each row in its own table. A foreign key is "
            "a column that references a primary key in another table, enforcing that the "
            "referenced row actually exists.",
            "FOREIGN KEY (customer_id) REFERENCES customers(id)",
        ),
        (
            "1NF, 2NF, 3NF",
            "1NF: every column holds a single, atomic value (no repeating groups). 2NF: 1NF "
            "plus every non-key column depends on the whole primary key, not part of it. 3NF: "
            "2NF plus no non-key column depends on another non-key column.",
            None,
        ),
        (
            "Why normalize",
            "Normalization removes redundant data so that a fact is stored in exactly one "
            "place. That prevents update anomalies, where changing a fact in one row but not "
            "its duplicates leaves the database internally inconsistent.",
            None,
        ),
        (
            "Composite and candidate keys",
            "A composite key is a primary key made of two or more columns whose combination "
            "is unique, even if no single column is. A candidate key is any column (or "
            "column set) that could have been chosen as the primary key — only one is picked; "
            "the rest remain unique constraints.",
            "PRIMARY KEY (order_id, product_id)  -- a composite key on a line-items table",
        ),
        (
            "Surrogate vs. natural keys",
            "A natural key is a column that already has real-world meaning, like an email "
            "address or a national ID number. A surrogate key is an artificial identifier "
            "— typically an auto-incrementing integer or a UUID — with no business meaning "
            "at all, added purely to serve as a stable primary key. Surrogate keys are "
            "popular because natural keys can turn out to change, or not be as unique as "
            "originally assumed.",
            None,
        ),
        (
            "Boyce-Codd Normal Form (BCNF)",
            "BCNF is a stricter version of 3NF: for every functional dependency X -> Y in "
            "the table, X must be a superkey. A table can technically satisfy 3NF while "
            "still having a subtle redundancy that BCNF catches — this gap between 3NF and "
            "BCNF specifically shows up when a table has multiple overlapping candidate keys.",
            None,
        ),
    ],
    "aggregation": [
        (
            "Aggregate functions",
            "COUNT, SUM, AVG, MIN, and MAX collapse many rows into one value. Without "
            "GROUP BY, they summarize the entire table into a single row.",
            "SELECT AVG(price) FROM products;",
        ),
        (
            "GROUP BY",
            "Splits rows into buckets sharing the same value in the grouped column(s), then "
            "an aggregate function is computed separately for each bucket.",
            "SELECT department, COUNT(*) FROM employees GROUP BY department;",
        ),
        (
            "HAVING vs. WHERE",
            "WHERE filters individual rows before grouping happens. HAVING filters the "
            "groups themselves, after aggregation — so it's the only place you can filter on "
            "an aggregate like COUNT(*) or AVG(x).",
            "SELECT department, COUNT(*) FROM employees GROUP BY department HAVING COUNT(*) > 5;",
        ),
        (
            "DISTINCT inside aggregates",
            "COUNT(DISTINCT column) counts only the unique, non-NULL values in that column, "
            "rather than every row — useful for questions like 'how many different customers "
            "placed an order', as opposed to 'how many orders'.",
            "SELECT COUNT(DISTINCT customer_id) FROM orders;",
        ),
        (
            "Grouping sets and ROLLUP",
            "Some databases support GROUP BY extensions like ROLLUP and grouping sets, which "
            "compute multiple levels of subtotal in a single query — for example, totals per "
            "city, per country, and one grand total — instead of running several separate "
            "GROUP BY queries and combining the results by hand.",
            "SELECT country, city, SUM(sales) FROM orders GROUP BY ROLLUP(country, city);",
        ),
        (
            "NULLs inside aggregates",
            "Aggregate functions like SUM, AVG, and MAX silently ignore NULL values rather "
            "than treating them as zero. That matters: AVG(salary) divides by the count of "
            "non-NULL salaries, not the total row count, so a column with several NULLs can "
            "produce a higher average than you'd expect if you assumed NULL meant zero.",
            "SELECT AVG(bonus) FROM employees;  -- ignores rows where bonus IS NULL",
        ),
    ],
    "transactions": [
        (
            "ACID",
            "Atomicity: a transaction fully happens or not at all. Consistency: it moves the "
            "database from one valid state to another. Isolation: concurrent transactions "
            "don't see each other's half-finished work. Durability: once committed, changes "
            "survive a crash.",
            None,
        ),
        (
            "COMMIT and ROLLBACK",
            "COMMIT makes every change in the current transaction permanent. ROLLBACK undoes "
            "everything done since the transaction started, as if it never happened.",
            "BEGIN; UPDATE accounts SET balance = balance - 100 WHERE id = 1; COMMIT;",
        ),
        (
            "Isolation levels",
            "They control how much one transaction can see of another's uncommitted changes "
            "— from READ UNCOMMITTED (sees everything, fastest, least safe) up to "
            "SERIALIZABLE (fully isolated, as if transactions ran one at a time).",
            None,
        ),
        (
            "Locking and deadlocks",
            "A shared (read) lock lets many transactions read the same row at once; an "
            "exclusive (write) lock blocks everyone else. A deadlock happens when two "
            "transactions each hold a lock the other is waiting for — the DBMS detects this "
            "and forces one transaction to roll back.",
            None,
        ),
        (
            "Savepoints",
            "A savepoint marks a point inside a transaction that you can roll back to "
            "without undoing the entire transaction — useful for handling a partial failure "
            "(like one bad row in a batch insert) without discarding everything else that "
            "already succeeded.",
            "SAVEPOINT before_risky_update;\n"
            "UPDATE accounts SET balance = balance - 100 WHERE id = 1;\n"
            "ROLLBACK TO before_risky_update;",
        ),
        (
            "The lost update problem",
            "A lost update happens when two transactions both read the same row, then both "
            "write back a new value based on what they read — the second write silently "
            "overwrites the first, and the first transaction's change is lost as if it "
            "never happened. Proper locking, or an optimistic check like a version column, "
            "prevents this.",
            None,
        ),
    ],
    "subqueries": [
        (
            "Scalar subqueries",
            "A query nested inside another query. When used with a comparison operator like "
            "> or =, it must return exactly one column and one row — a single value.",
            "SELECT name FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);",
        ),
        (
            "Correlated subqueries",
            "A subquery that references a column from the outer query, so it can't run on "
            "its own — it's re-evaluated once for every row the outer query considers.",
            "SELECT name FROM employees e WHERE EXISTS "
            "(SELECT 1 FROM orders o WHERE o.employee_id = e.id);",
        ),
        (
            "IN vs. EXISTS",
            "IN checks whether a value matches any value in a list or subquery result. "
            "EXISTS checks only whether a correlated subquery returns any row at all, "
            "without caring about the actual values — often faster, and safer around NULLs.",
            "SELECT * FROM customers c WHERE EXISTS "
            "(SELECT 1 FROM orders o WHERE o.customer_id = c.id);",
        ),
        (
            "Set operations: UNION, INTERSECT, EXCEPT",
            "These combine the results of two queries with matching columns. UNION merges "
            "them and removes duplicates (UNION ALL keeps duplicates). INTERSECT keeps only "
            "rows appearing in both. EXCEPT keeps rows from the first query not present in "
            "the second.",
            "SELECT email FROM newsletter_a UNION SELECT email FROM newsletter_b;",
        ),
        (
            "ANY and ALL",
            "ANY (or SOME) compares a value against a list from a subquery and is true if "
            "it matches at least one row; ALL requires the comparison to hold against every "
            "row the subquery returns. `> ANY (...)` means greater than the smallest value "
            "returned; `> ALL (...)` means greater than every value returned — i.e. greater "
            "than the maximum.",
            "SELECT * FROM products WHERE price > ALL "
            "(SELECT price FROM products WHERE category = 'budget');",
        ),
        (
            "Correlated subqueries in SELECT",
            "A subquery can also appear directly in the SELECT list to compute a per-row "
            "value, most often correlated to the outer row. This is a common alternative to "
            "a LEFT JOIN plus GROUP BY when you only need one derived value per row rather "
            "than a full join.",
            "SELECT c.name, (SELECT COUNT(*) FROM orders o WHERE o.customer_id = c.id) "
            "AS order_count FROM customers c;",
        ),
    ],
    "views-indexes": [
        (
            "Views",
            "A view is a saved SELECT statement that you can query like a table. A standard "
            "view doesn't store its own data — it re-runs the underlying query each time "
            "it's referenced, so it's always current.",
            "CREATE VIEW active_customers AS SELECT * FROM customers WHERE is_active = 1;",
        ),
        (
            "Indexes",
            "An index is a separate data structure (commonly a B-tree) built on one or more "
            "columns that lets the database find matching rows without scanning the whole "
            "table. It speeds up reads at the cost of extra storage and slower writes, since "
            "the index has to be updated too.",
            "CREATE INDEX idx_orders_customer ON orders(customer_id);",
        ),
        (
            "When indexes don't help",
            "An index on a column won't be used if the query wraps that column in a "
            "function, uses a leading wildcard like LIKE '%abc', or if the column has very "
            "low cardinality (few distinct values) — the database may decide a full scan is "
            "actually cheaper.",
            None,
        ),
        (
            "Reading EXPLAIN",
            "EXPLAIN shows the query plan the database intends to use — which indexes (if "
            "any) it will use, in what order tables are joined, and where it expects to scan "
            "instead of seek. It's the standard way to confirm whether an index is actually "
            "helping.",
            "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;",
        ),
        (
            "Materialized views",
            "Unlike a standard view, a materialized view actually stores its query's result "
            "physically on disk, like a table. That makes reads much faster, at the cost of "
            "the data going stale until the view is manually or periodically refreshed — a "
            "tradeoff between freshness and speed.",
            "CREATE MATERIALIZED VIEW monthly_sales AS SELECT ...;  -- syntax varies by database",
        ),
        (
            "Partial indexes",
            "A partial index only covers rows matching a WHERE condition, rather than the "
            "whole table — for example, indexing only orders where status = 'pending'. This "
            "keeps the index smaller and faster to maintain when queries only ever care "
            "about a subset of rows.",
            "CREATE INDEX idx_pending_orders ON orders(customer_id) WHERE status = 'pending';",
        ),
    ],
    "procedures-triggers": [
        (
            "Stored procedures",
            "A named, precompiled block of SQL stored inside the database itself, callable "
            "with parameters. It centralizes logic in one place and avoids sending several "
            "separate queries back and forth over the network.",
            "CALL calculate_monthly_bonus(employee_id);",
        ),
        (
            "Triggers",
            "A block of code the database runs automatically in response to an INSERT, "
            "UPDATE, or DELETE on a table — the application doesn't have to remember to call "
            "it.",
            "CREATE TRIGGER after_order_insert AFTER INSERT ON orders ...",
        ),
        (
            "BEFORE vs. AFTER triggers",
            "A BEFORE trigger runs before the write happens, so it can inspect or even "
            "modify the incoming row (e.g. validating or normalizing data). An AFTER trigger "
            "runs once the write has already happened, typically used for logging or "
            "cascading updates to other tables.",
            None,
        ),
        (
            "Functions vs. procedures",
            "A function returns a single value and can be used directly inside a SELECT "
            "expression. A procedure performs one or more actions and is invoked on its own "
            "with CALL — it isn't a value, so it can't be embedded inside another query.",
            None,
        ),
        (
            "Trigger recursion risk",
            "A trigger that itself performs an INSERT/UPDATE/DELETE on the same table (or a "
            "table with its own trigger back to the first) can chain into other triggers, "
            "and in the worst case trigger itself again. Most databases limit or disable "
            "this recursion by default, but it's a common source of subtle bugs when it's "
            "allowed.",
            None,
        ),
        (
            "Parameters and return values",
            "A stored procedure can accept IN parameters (input), OUT parameters (a value "
            "handed back to the caller), or INOUT parameters (both). This lets a single "
            "procedure be reused with different inputs, similar to a function in any "
            "programming language — except the logic runs inside the database rather than "
            "the application.",
            "CALL transfer_funds(IN from_account, IN to_account, IN amount, OUT success);",
        ),
    ],
    "window-functions": [
        (
            "What is a window function",
            "A window function computes a value across a set of related rows — without "
            "collapsing them into one row the way GROUP BY does. Every input row still "
            "appears in the output, now with an extra computed column.",
            "SELECT name, salary, AVG(salary) OVER () AS company_avg FROM employees;",
        ),
        (
            "PARTITION BY",
            "PARTITION BY divides rows into groups the window function operates within, "
            "similar in spirit to GROUP BY, but the rows stay ungrouped in the output — each "
            "row just gets its partition's computed value attached.",
            "SELECT name, department, AVG(salary) OVER (PARTITION BY department) "
            "FROM employees;",
        ),
        (
            "ROW_NUMBER, RANK, DENSE_RANK",
            "All three number rows within a partition in order. ROW_NUMBER always assigns "
            "unique, sequential numbers even to ties. RANK gives tied rows the same number "
            "but skips the next number(s). DENSE_RANK gives tied rows the same number without "
            "skipping any.",
            "SELECT name, RANK() OVER (ORDER BY score DESC) FROM results;",
        ),
        (
            "Running totals",
            "Adding ORDER BY inside OVER() turns an aggregate into a running (cumulative) "
            "calculation — each row's value includes all prior rows in that order, instead "
            "of the whole partition at once.",
            "SELECT order_date, amount, SUM(amount) OVER (ORDER BY order_date) AS running_total "
            "FROM sales;",
        ),
        (
            "LAG and LEAD",
            "LAG() looks back to a previous row's value within the same ordered window, and "
            "LEAD() looks ahead to a following row's value — both without needing a "
            "self-join. They're the standard way to compare a row to the one before or "
            "after it, like calculating day-over-day change.",
            "SELECT order_date, amount, amount - LAG(amount) OVER (ORDER BY order_date) "
            "AS change_from_prior FROM sales;",
        ),
        (
            "Frame clauses (ROWS BETWEEN)",
            "By default, a window function's ORDER BY considers all rows from the start of "
            "the partition up to the current row. A frame clause like ROWS BETWEEN lets you "
            "narrow that further — for example, only the 2 preceding rows — which is how "
            "you'd compute something like a moving average.",
            "SELECT order_date, AVG(amount) OVER (ORDER BY order_date "
            "ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_avg FROM sales;",
        ),
    ],
    "er-modeling": [
        (
            "Entities and relationships",
            "An ER diagram models real-world things as entities (which become tables) and "
            "the associations between them as relationships. Some relationships need their "
            "own table to represent properly, depending on their cardinality.",
            None,
        ),
        (
            "Cardinality",
            "Describes how many instances of one entity can relate to instances of another: "
            "one-to-one (1:1), one-to-many (1:N), or many-to-many (M:N). Cardinality "
            "determines how the relationship should be implemented in tables.",
            None,
        ),
        (
            "Constraints",
            "Schema-level rules that reject invalid data before it's ever stored: NOT NULL "
            "requires a value, UNIQUE forbids duplicates, CHECK enforces a custom condition, "
            "and DEFAULT supplies a value when none is given.",
            "CREATE TABLE products (price REAL CHECK (price > 0), stock INTEGER DEFAULT 0);",
        ),
        (
            "Many-to-many via a junction table",
            "A many-to-many relationship can't be stored directly in either table — instead "
            "you create a junction (associative) table holding a foreign key to each side, "
            "with one row per pairing.",
            "CREATE TABLE enrollments (student_id INT, course_id INT, "
            "PRIMARY KEY (student_id, course_id));",
        ),
        (
            "Weak entities",
            "A weak entity can't be uniquely identified by its own attributes alone — it "
            "depends on a related 'owner' entity's primary key, combined with a partial key "
            "of its own, to form a full identity. A hotel room, for instance, only makes "
            "sense identified in the context of a specific hotel.",
            "CREATE TABLE rooms (hotel_id INT, room_number INT, "
            "PRIMARY KEY (hotel_id, room_number), "
            "FOREIGN KEY (hotel_id) REFERENCES hotels(id));",
        ),
        (
            "Participation constraints",
            "Participation describes whether every instance of an entity must take part in "
            "a relationship (total participation) or only some do (partial participation). "
            "If every employee must belong to a department, that's total participation on "
            "the employee side; if some departments currently have zero employees, "
            "participation on the department side is partial.",
            None,
        ),
    ],
    "dbms-architecture": [
        (
            "The three-schema architecture",
            "Every standard DBMS separates concerns into three levels. The internal schema "
            "describes how data is physically stored on disk. The conceptual schema "
            "describes the logical structure of the whole database — the tables, columns, "
            "and relationships — independent of storage details. The external schema "
            "describes the views individual users or applications see, which may expose "
            "only a subset of the conceptual schema.",
            None,
        ),
        (
            "Data independence",
            "Physical data independence means the internal (storage) schema can change — "
            "switching file organization, adding an index — without requiring any change to "
            "the conceptual schema or the applications built on it. Logical data "
            "independence means the conceptual schema can change without breaking the "
            "external schemas (views/applications) built on top of it — a stronger, harder "
            "guarantee to maintain.",
            None,
        ),
        (
            "The relational model",
            "Data is represented as relations: tables made up of tuples (rows) and "
            "attributes (columns), with no meaningful order to either. Its theoretical "
            "foundation is relational algebra — operations like selection, projection, and "
            "join — which is what SQL compiles down to conceptually.",
            "-- A relation 'employees' with tuples (rows) and attributes (columns)",
        ),
        (
            "Alternative data models",
            "Before the relational model dominated, the hierarchical model organized data "
            "as a tree where each record has exactly one parent, and the network model "
            "generalized this to a graph where a record can have multiple parents. Modern "
            "NoSQL and object-oriented models trade some of the relational model's rigid "
            "structure and strong consistency guarantees for flexibility or horizontal "
            "scalability in specific workloads.",
            None,
        ),
        (
            "The data dictionary (system catalog)",
            "The data dictionary is metadata the DBMS keeps about itself — the list of "
            "tables, columns, data types, constraints, indexes, and users. Applications and "
            "the query optimizer both read from it constantly; SQL tools like "
            "`information_schema` or `sqlite_master` are just structured views into this "
            "catalog.",
            "SELECT name FROM sqlite_master WHERE type = 'table';",
        ),
        (
            "Client-server vs. distributed architecture",
            "In a classic client-server architecture, a single central database server "
            "handles all data and processing while clients send it queries over a network. "
            "A distributed database instead spreads data across multiple physical nodes, "
            "trading some complexity (keeping nodes consistent, handling network "
            "partitions) for scalability and fault tolerance that a single server can't "
            "offer.",
            None,
        ),
    ],
    "indexing-structures": [
        (
            "File organization methods",
            "A heap (unordered) file appends new records wherever there's space — inserts "
            "are fast, but finding a record means scanning the whole file. A sequential "
            "(sorted) file keeps records ordered by a key, making range queries fast, but "
            "inserting into the middle is expensive since later records must shift. A "
            "hashed file applies a hash function to a key to jump straight to the right "
            "bucket, giving very fast exact-match lookups but no help at all for range "
            "queries.",
            None,
        ),
        (
            "B-tree vs. B+ tree",
            "A B-tree stores both keys and data pointers at every node, internal and leaf "
            "alike. A B+ tree stores data pointers only at the leaf level, and links the "
            "leaves together in a chain. That makes B+ trees better for range scans — once "
            "you find the starting leaf, you just walk the linked leaves — which is why "
            "almost every relational database uses B+ trees for its indexes.",
            None,
        ),
        (
            "Clustered vs. non-clustered index",
            "A clustered index determines the actual physical storage order of the table's "
            "rows — because there's only one physical order, a table can have at most one "
            "clustered index. A non-clustered index is a separate structure that stores "
            "keys alongside pointers back to the real row locations, and a table can have "
            "many of them.",
            None,
        ),
        (
            "Hash indexes",
            "A hash index maps a key straight to a bucket via a hash function, making it "
            "extremely fast for exact-match ('=') lookups. But because hashing scrambles "
            "the key's order, a hash index gives no useful ordering for range conditions "
            "like '>' or BETWEEN — a B+ tree is the right tool for those instead.",
            None,
        ),
        (
            "Bitmap indexes",
            "A bitmap index represents each distinct value in a column as a bitmap — a "
            "string of 0s and 1s, one bit per row — marking which rows contain that value. "
            "They're extremely space-efficient and fast for low-cardinality columns, like a "
            "status flag with only a few possible values, which is exactly the case where a "
            "B+ tree index performs poorly.",
            None,
        ),
        (
            "Covering index / index-only scan",
            "A covering index includes every column a query needs, not just the one being "
            "filtered on — so the database can answer the query directly from the index "
            "itself, without a second lookup back to the actual table row. This "
            "'index-only scan' is one of the most effective query optimizations available, "
            "since it can roughly halve the I/O work for that query.",
            "CREATE INDEX idx_covering ON orders(customer_id, order_date, amount);",
        ),
    ],
    "concurrency-recovery": [
        (
            "Two-Phase Locking (2PL)",
            "A transaction following 2PL is split into a growing phase, where it can "
            "acquire locks but not release any, and a shrinking phase, where it can release "
            "locks but not acquire any new ones. This guarantees the transaction schedule "
            "is serializable — but 2PL alone doesn't prevent deadlocks, since two "
            "transactions can still each hold a lock the other is waiting for.",
            None,
        ),
        (
            "Timestamp ordering",
            "Instead of using locks, each transaction is assigned a unique timestamp when "
            "it starts. Conflicting operations are required to happen in timestamp order; "
            "if a transaction tries to act out of order relative to another, it's aborted "
            "and restarted with a new timestamp rather than being blocked.",
            None,
        ),
        (
            "Optimistic concurrency control",
            "Transactions run freely without acquiring any locks, then are validated for "
            "conflicts only at commit time. If validation finds a conflict, the transaction "
            "is rolled back and retried. This performs well when conflicts are rare, since "
            "transactions never waste time waiting on locks that usually wouldn't have "
            "mattered anyway.",
            None,
        ),
        (
            "Log-based recovery",
            "Under write-ahead logging, the DBMS records every change to a durable log "
            "before applying it to the actual data. After a crash, recovery replays this "
            "log: committed transactions are redone to make sure their effects are fully "
            "applied, and uncommitted transactions are undone so no partial work survives.",
            None,
        ),
        (
            "Checkpointing",
            "A checkpoint is a point where the DBMS flushes all its in-memory changes to "
            "disk and records that fact in the log. On recovery after a crash, the database "
            "only needs to replay the log from the most recent checkpoint onward, rather "
            "than from the very beginning of the log — dramatically shortening recovery "
            "time.",
            None,
        ),
        (
            "Shadow paging",
            "Shadow paging is an alternative to log-based recovery: instead of logging "
            "changes, the DBMS keeps two page tables — a stable 'shadow' copy representing "
            "the last consistent state, and a 'current' copy being modified. A transaction "
            "only becomes visible when the current table atomically replaces the shadow "
            "table, so a crash mid-transaction just leaves the old shadow table intact.",
            None,
        ),
    ],
}


# (question, A, B, C, D, correct_letter, difficulty, hint, concept_title)
QUESTIONS = {
    "sql-basics": [
        ("Which clause filters rows before any aggregation happens?",
         "HAVING", "WHERE", "GROUP BY", "ORDER BY", "B", "easy",
         "Filtering individual rows, as opposed to filtering groups, is WHERE's job.",
         "SELECT and WHERE"),
        ("What does `SELECT * FROM users LIMIT 3;` return?",
         "The first 3 columns of every row", "3 randomly chosen rows",
         "The first 3 rows in the result set", "All rows, 3 at a time",
         "C", "easy",
         "LIMIT caps the number of rows returned, applied after any ordering.",
         "ORDER BY and LIMIT"),
        ("Which comparison correctly finds rows where `manager_id` is unknown?",
         "manager_id = NULL", "manager_id == NULL", "manager_id IS NULL", "manager_id != NULL",
         "C", "easy",
         "NULL can't be compared with '=' — it isn't equal to anything, not even itself.",
         "NULL handling"),
        ("`SELECT name FROM students ORDER BY grade DESC LIMIT 1;` returns:",
         "The student with the lowest grade", "The student with the highest grade",
         "All students sorted by grade", "A random student",
         "B", "medium",
         "DESC sorts highest-first, and LIMIT 1 keeps only the top row.",
         "ORDER BY and LIMIT"),
        ("Which of these is NOT a valid reason a row might be excluded by a WHERE clause?",
         "The condition evaluates to FALSE", "The condition evaluates to NULL",
         "The column referenced doesn't exist in SELECT", "The condition evaluates to TRUE but on the wrong row",
         "C", "hard",
         "A WHERE clause can reference any column in the table, not just ones listed in SELECT.",
         "SELECT and WHERE"),
        ("What's the default sort order of `ORDER BY price`?",
         "Ascending", "Descending", "Undefined/random", "Alphabetical only",
         "A", "easy",
         "Without ASC or DESC specified, SQL sorts ascending (smallest/earliest first) by default.",
         "ORDER BY and LIMIT"),
        ("`SELECT DISTINCT department FROM employees;` returns:",
         "Every employee row, deduplicated entirely",
         "One row per unique department value",
         "An error, DISTINCT needs GROUP BY",
         "Only departments with more than one employee",
         "B", "easy",
         "DISTINCT removes duplicate rows from the selected columns — here, just department.",
         "Filtering operators: BETWEEN, IN, LIKE"),
        ("Which WHERE clause finds products priced from 10 to 50, inclusive, whose name starts with 'A'?",
         "price BETWEEN 10 AND 50 AND name LIKE 'A%'",
         "price IN (10, 50) AND name LIKE '%A'",
         "price BETWEEN 10 AND 50 OR name LIKE 'A_'",
         "price = 10-50 AND name = 'A*'",
         "A", "medium",
         "BETWEEN is inclusive of both ends, and a trailing % in LIKE matches anything after 'A'.",
         "Filtering operators: BETWEEN, IN, LIKE"),
    ],
    "joins": [
        ("An INNER JOIN between orders and customers returns:",
         "All orders, with NULLs for customers that don't exist",
         "Only orders that have a matching customer",
         "All customers, even those with no orders",
         "Every possible combination of orders and customers",
         "B", "easy",
         "INNER JOIN keeps only rows where the join condition finds a match on both sides.",
         "INNER JOIN"),
        ("You want every customer, even ones with zero orders. Which join do you use?",
         "INNER JOIN", "RIGHT JOIN customers", "LEFT JOIN customers ... orders", "CROSS JOIN",
         "C", "medium",
         "Put customers on the LEFT side of a LEFT JOIN so none of them get dropped.",
         "LEFT JOIN"),
        ("`SELECT c.name, o.id FROM customers c LEFT JOIN orders o ON o.customer_id=c.id WHERE o.id IS NULL;` finds:",
         "Customers who have placed at least one order",
         "Orders with no matching customer",
         "Customers who have never placed an order",
         "All customers regardless of orders",
         "C", "hard",
         "The LEFT JOIN keeps unmatched customers with NULL order columns — filtering on that NULL isolates them.",
         "LEFT JOIN"),
        ("A self join is best described as:",
         "Joining a table to a completely unrelated table",
         "A table joined to itself, usually via two aliases",
         "A join with no ON condition",
         "A join that always returns zero rows",
         "B", "medium",
         "Think of an employees table joined to itself to pair each employee with their manager.",
         "Self join"),
        ("Which join type can produce a row where columns from one side are entirely NULL?",
         "INNER JOIN", "LEFT JOIN", "Both A and B always do", "Neither ever does",
         "B", "medium",
         "INNER JOIN never introduces NULLs from a missing match — only outer joins (like LEFT JOIN) do.",
         "LEFT JOIN"),
        ("To pair each employee with their manager's name, stored in the same employees table, you'd use:",
         "A CROSS JOIN", "A self join", "A UNION", "A subquery only, joins aren't possible",
         "B", "medium",
         "Since manager_id points back into the same table, you alias the table twice and join it to itself.",
         "Self join"),
        ("A CROSS JOIN between a 3-row table and a 4-row table produces:",
         "3 rows", "4 rows", "7 rows", "12 rows",
         "D", "medium",
         "CROSS JOIN produces the full Cartesian product — every row paired with every row, so 3 x 4.",
         "FULL OUTER JOIN and CROSS JOIN"),
        ("A FULL OUTER JOIN differs from a LEFT JOIN in that it:",
         "Also keeps unmatched rows from the right table, not just the left",
         "Never returns any NULLs",
         "Only returns matching rows",
         "Requires both tables to have the same number of rows",
         "A", "hard",
         "LEFT JOIN protects the left table's rows only; FULL OUTER JOIN protects both sides from being dropped.",
         "FULL OUTER JOIN and CROSS JOIN"),
    ],
    "keys-normalization": [
        ("A foreign key's main job is to:",
         "Speed up SELECT queries automatically",
         "Guarantee the referenced row actually exists in the other table",
         "Make a column unique",
         "Encrypt sensitive data",
         "B", "easy",
         "A foreign key enforces referential integrity — you can't reference a row that isn't there.",
         "Primary vs. Foreign key"),
        ("A table storing `{student_id, courses: 'Math, Physics, Chemistry'}` violates:",
         "1NF, because the courses column isn't atomic",
         "2NF only", "3NF only", "Nothing, this is a valid design",
         "A", "medium",
         "1NF requires each column to hold a single, indivisible value — a comma-separated list isn't atomic.",
         "1NF, 2NF, 3NF"),
        ("The main problem normalization solves is:",
         "Slow query performance", "Update anomalies from redundant data",
         "Too many tables", "Lack of foreign keys",
         "B", "medium",
         "When the same fact is duplicated across rows, updating it in only one place leaves the data inconsistent.",
         "Why normalize"),
        ("In 2NF, every non-key column must depend on:",
         "Any column in the table", "The whole primary key, not just part of it",
         "Nothing in particular", "A foreign key",
         "B", "hard",
         "2NF specifically targets partial dependency, which only applies when the primary key has more than one column.",
         "1NF, 2NF, 3NF"),
        ("A primary key column can contain:",
         "Duplicate values, but not NULLs", "NULLs, but not duplicates",
         "Neither duplicates nor NULLs", "Both duplicates and NULLs",
         "C", "easy",
         "A primary key must uniquely identify every row, so both duplicates and NULLs are disallowed.",
         "Primary vs. Foreign key"),
        ("3NF eliminates dependencies where:",
         "A non-key column depends on another non-key column",
         "A key column depends on a non-key column",
         "Two tables share a foreign key",
         "A column is left NULL",
         "A", "hard",
         "That's a transitive dependency — 3NF requires non-key columns to depend only on the key, directly.",
         "1NF, 2NF, 3NF"),
        ("A composite key is best described as:",
         "A key that's automatically generated by the database",
         "Two or more columns whose combination uniquely identifies a row",
         "A foreign key pointing to two tables at once",
         "A key with no data type",
         "B", "medium",
         "No single column is unique on its own — only the combination of columns identifies a row.",
         "Composite and candidate keys"),
        ("If a table has two different columns that could each independently identify a row, they are both:",
         "Foreign keys", "Composite keys", "Candidate keys", "Surrogate keys",
         "C", "medium",
         "Any column set that qualifies to be the primary key, whether chosen or not, is a candidate key.",
         "Composite and candidate keys"),
    ],
    "aggregation": [
        ("`SELECT AVG(price) FROM products;` with no WHERE or GROUP BY returns:",
         "One row: the average across all products",
         "One row per product",
         "An error, AVG needs GROUP BY",
         "The average of only the first 10 rows",
         "A", "easy",
         "Without GROUP BY, an aggregate function treats the whole table as a single group.",
         "Aggregate functions"),
        ("`SELECT department, COUNT(*) FROM employees GROUP BY department;` produces:",
         "One row total, with the overall employee count",
         "One row per employee",
         "One row per distinct department, with its own count",
         "An error, since COUNT needs a WHERE clause",
         "C", "easy",
         "GROUP BY buckets rows by department first, then COUNT(*) is computed separately per bucket.",
         "GROUP BY"),
        ("To keep only departments with more than 5 employees, after grouping, you use:",
         "WHERE COUNT(*) > 5", "HAVING COUNT(*) > 5",
         "GROUP BY COUNT(*) > 5", "ORDER BY COUNT(*) > 5",
         "B", "medium",
         "WHERE can't reference an aggregate like COUNT(*) — that filtering happens with HAVING, after grouping.",
         "HAVING vs. WHERE"),
        ("Which runs first in query execution order?",
         "HAVING", "WHERE", "SELECT's column list", "ORDER BY",
         "B", "hard",
         "Logical order is roughly: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY.",
         "HAVING vs. WHERE"),
        ("`COUNT(*)` differs from `COUNT(column_name)` in that:",
         "They always return the same result",
         "COUNT(*) counts all rows; COUNT(column) skips NULLs in that column",
         "COUNT(column) counts all rows; COUNT(*) skips NULLs",
         "COUNT(*) is invalid SQL",
         "B", "medium",
         "COUNT(*) counts rows regardless of content; COUNT(column) only counts rows where that column isn't NULL.",
         "Aggregate functions"),
        ("You need average salary per department, but only for departments averaging above 50000. You'd write:",
         "GROUP BY department first, then HAVING AVG(salary) > 50000",
         "WHERE AVG(salary) > 50000, no GROUP BY needed",
         "ORDER BY AVG(salary) > 50000",
         "It's impossible in a single query",
         "A", "medium",
         "Group first to get per-department averages, then use HAVING to filter those computed averages.",
         "HAVING vs. WHERE"),
        ("`SELECT COUNT(DISTINCT customer_id) FROM orders;` tells you:",
         "The total number of orders placed",
         "The number of different customers who placed at least one order",
         "The number of customers in the whole customers table",
         "An error — DISTINCT can't be used inside COUNT",
         "B", "medium",
         "DISTINCT inside COUNT collapses repeated customer_ids before counting, so each customer counts once.",
         "DISTINCT inside aggregates"),
        ("`SELECT department, role, COUNT(*) FROM employees GROUP BY department, role;` groups rows by:",
         "department only", "role only",
         "Every unique combination of department and role", "Nothing — this is invalid SQL",
         "C", "medium",
         "Grouping by multiple columns buckets rows by the combination of all listed columns together.",
         "GROUP BY"),
    ],
    "transactions": [
        ("The 'A' in ACID stands for:",
         "Availability", "Atomicity", "Aggregation", "Authorization",
         "B", "easy",
         "Atomicity means the transaction happens completely, or not at all — no partial writes.",
         "ACID"),
        ("If a transaction fails halfway through, a properly ACID-compliant database will:",
         "Keep the partial changes that succeeded",
         "Roll back all changes made so far in that transaction",
         "Crash and require manual repair",
         "Apply the changes to a random other row instead",
         "B", "easy",
         "Atomicity guarantees an all-or-nothing outcome — a failed transaction leaves no partial trace.",
         "COMMIT and ROLLBACK"),
        ("Which statement makes a transaction's changes permanent?",
         "ROLLBACK", "COMMIT", "BEGIN", "SAVE",
         "B", "easy",
         "COMMIT finalizes the transaction; before that point, ROLLBACK can still undo everything.",
         "COMMIT and ROLLBACK"),
        ("The 'I' in ACID (Isolation) primarily protects against:",
         "Data loss during a crash",
         "One transaction seeing another transaction's uncommitted changes",
         "Slow query performance",
         "Duplicate primary keys",
         "B", "medium",
         "Isolation is about concurrent transactions not interfering with each other's in-progress work.",
         "ACID"),
        ("SERIALIZABLE isolation, compared to READ UNCOMMITTED, is:",
         "Less safe but faster", "More safe but typically slower due to stricter locking",
         "Identical in behavior", "Only relevant to single-user databases",
         "B", "hard",
         "SERIALIZABLE makes concurrent transactions behave as if run one after another — safer, at a performance cost.",
         "Isolation levels"),
        ("Durability guarantees that:",
         "A transaction runs fast", "Committed changes survive even a crash right after commit",
         "Two transactions can't run at the same time", "Data is automatically backed up offsite",
         "B", "medium",
         "Once a COMMIT succeeds, durability promises that change won't be lost, even if the system crashes a moment later.",
         "ACID"),
        ("A deadlock happens when:",
         "A transaction takes too long to run",
         "Two transactions each hold a lock the other is waiting for",
         "A query has no WHERE clause",
         "A table has no primary key",
         "B", "medium",
         "Each transaction is stuck waiting on the other — neither can proceed until the database intervenes.",
         "Locking and deadlocks"),
        ("A shared (read) lock, compared to an exclusive (write) lock, allows:",
         "Only one transaction to hold it at a time, just like an exclusive lock",
         "Multiple transactions to hold it concurrently, as long as none are writing",
         "No transaction to read the row at all",
         "Unlimited writes from any transaction",
         "B", "medium",
         "Shared locks are compatible with each other — many readers can coexist — but not with an exclusive lock.",
         "Locking and deadlocks"),
    ],
    "subqueries": [
        ("A subquery used with `salary > (...)` must return:",
         "A single value (one row, one column)",
         "A whole table",
         "Exactly two columns",
         "Nothing — subqueries can't be used with comparison operators",
         "A", "easy",
         "A scalar comparison like > needs exactly one value on each side to compare against.",
         "Scalar subqueries"),
        ("A correlated subquery is one that:",
         "Runs completely independently of the outer query",
         "References a column from the outer query and re-runs per outer row",
         "Can only appear in the FROM clause",
         "Always returns zero rows",
         "B", "medium",
         "Because it depends on the outer row's value, it can't be evaluated just once up front.",
         "Correlated subqueries"),
        ("Compared to IN, EXISTS is often preferred with correlated subqueries because it:",
         "Only checks whether any matching row exists, ignoring NULLs in the matched values",
         "Always runs slower",
         "Can only be used with numeric columns",
         "Doesn't require a subquery at all",
         "A", "medium",
         "EXISTS just asks 'does at least one row match', sidestepping some of the NULL pitfalls IN can hit.",
         "IN vs. EXISTS"),
        ("`SELECT a FROM t1 UNION SELECT a FROM t2;` differs from UNION ALL in that it:",
         "Keeps duplicate rows across both result sets",
         "Removes duplicate rows across both result sets",
         "Only works on numeric columns",
         "Requires both tables to have identical names",
         "B", "easy",
         "UNION deduplicates the combined result; UNION ALL keeps every row, duplicates included.",
         "Set operations: UNION, INTERSECT, EXCEPT"),
        ("Which set operation returns only rows that appear in both queries' results?",
         "UNION", "UNION ALL", "INTERSECT", "EXCEPT",
         "C", "medium",
         "INTERSECT keeps the overlap between the two result sets — rows present in both.",
         "Set operations: UNION, INTERSECT, EXCEPT"),
        ("A classic pitfall: `WHERE id NOT IN (SELECT manager_id FROM employees)` can unexpectedly return zero rows because:",
         "NOT IN is invalid SQL", "If the subquery returns even one NULL, the whole NOT IN evaluates to unknown",
         "Subqueries can't be used with NOT IN", "manager_id must be a primary key",
         "B", "hard",
         "Comparing against a NULL inside the list makes every comparison unknown, so no row can satisfy NOT IN.",
         "IN vs. EXISTS"),
        ("EXCEPT (or MINUS in some databases) is useful for finding:",
         "Rows common to two queries",
         "Rows in the first query's results that don't appear in the second's",
         "The union of two queries with duplicates kept",
         "Rows where a column is NULL",
         "B", "medium",
         "EXCEPT subtracts the second result set from the first, keeping what's left over.",
         "Set operations: UNION, INTERSECT, EXCEPT"),
        ("A subquery placed inside a FROM clause acts as:",
         "An error — subqueries can't go in FROM",
         "A temporary, derived table that the outer query can select from",
         "A trigger", "A view that persists after the query finishes",
         "B", "medium",
         "The database runs the inner query first and treats its result as if it were a regular table.",
         "Scalar subqueries"),
    ],
    "views-indexes": [
        ("A view is best described as:",
         "A physical copy of a table's data, refreshed nightly",
         "A saved SELECT statement you can query like a table",
         "A type of index",
         "A backup of the database",
         "B", "easy",
         "A standard view has no data of its own — it re-runs its underlying query whenever it's used.",
         "Views"),
        ("By default, does a view store its own copy of the underlying data?",
         "Yes, always", "No — it re-executes the underlying query each time it's queried",
         "Only if it has an index", "Only for numeric columns",
         "B", "medium",
         "That's what keeps a standard view always up to date: it has no stored data to go stale.",
         "Views"),
        ("The main purpose of an index is to:",
         "Guarantee data is never duplicated",
         "Speed up lookups on a column, at some cost to write performance",
         "Automatically back up the table",
         "Enforce foreign key constraints",
         "B", "easy",
         "An index trades a bit of extra storage and slower writes for much faster reads on that column.",
         "Indexes"),
        ("An index is most valuable on a column that is:",
         "Frequently filtered on and has many distinct values",
         "Rarely queried",
         "A boolean with only two possible values",
         "Never used in a WHERE clause",
         "A", "medium",
         "High-cardinality columns that show up often in WHERE/JOIN conditions benefit the most from an index.",
         "When indexes don't help"),
        ("`WHERE name LIKE '%smith'` (leading wildcard) typically:",
         "Uses the index on name efficiently",
         "Prevents the database from using a standard index on name effectively",
         "Is invalid SQL", "Always runs faster than an exact match",
         "B", "hard",
         "A leading % means there's no fixed prefix to seek to, so the index can't narrow the search the usual way.",
         "When indexes don't help"),
        ("The purpose of running EXPLAIN before a query is to:",
         "Actually execute the query twice",
         "See the query plan — which indexes and scan strategy the database intends to use",
         "Automatically add missing indexes",
         "Convert the query into a stored procedure",
         "B", "medium",
         "EXPLAIN reveals the plan without necessarily running the full query, letting you check index usage.",
         "Reading EXPLAIN"),
        ("In a composite index on (last_name, first_name), a query filtering only on first_name:",
         "Always uses the index efficiently",
         "Generally can't use the index efficiently, since last_name is the leading column",
         "Is invalid SQL",
         "Automatically creates a second index",
         "B", "hard",
         "Composite indexes are ordered by their first column first — skipping it usually defeats the index's structure.",
         "Indexes"),
        ("A downside of adding too many indexes to a table is:",
         "SELECT queries become impossible",
         "INSERT/UPDATE/DELETE become slower, and storage use increases",
         "The table can no longer have a primary key",
         "Views stop working",
         "B", "medium",
         "Every index has to be updated on every write, so more indexes means more work per write.",
         "Indexes"),
    ],
    "procedures-triggers": [
        ("A stored procedure is best described as:",
         "A named block of SQL stored in the database, callable with parameters",
         "A type of index", "A backup mechanism", "A constraint on a column",
         "A", "easy",
         "It's reusable server-side logic, invoked with CALL, that lives inside the database itself.",
         "Stored procedures"),
        ("A trigger is code that:",
         "Must be called manually every time",
         "Runs automatically in response to an INSERT, UPDATE, or DELETE",
         "Only runs when the database starts up",
         "Replaces the need for a primary key",
         "B", "easy",
         "Triggers fire on their own when the specified data-changing event happens — no manual call needed.",
         "Triggers"),
        ("To reject or normalize an incoming row before it's written, you'd use:",
         "An AFTER trigger", "A BEFORE trigger", "A stored function only", "A view",
         "B", "medium",
         "A BEFORE trigger runs ahead of the write, while there's still a chance to inspect or modify the row.",
         "BEFORE vs. AFTER triggers"),
        ("Which of these can be used directly inside a SELECT expression, like `SELECT get_tax(100)`?",
         "A stored procedure", "A function", "A trigger", "An index",
         "B", "medium",
         "Functions return a single value and slot into an expression; procedures are called on their own, not embedded.",
         "Functions vs. procedures"),
        ("A common use for an AFTER INSERT trigger is:",
         "Validating the row before it's saved",
         "Writing an audit log entry once the row has been saved",
         "Preventing the insert entirely",
         "Creating a new table",
         "B", "medium",
         "Since the row already exists at this point, AFTER triggers are well suited to logging what just happened.",
         "BEFORE vs. AFTER triggers"),
        ("A commonly cited risk of relying heavily on triggers is:",
         "They make queries run faster automatically",
         "Hidden side effects that make application behavior hard to trace and debug",
         "They can't access the row that changed",
         "They only work with SELECT statements",
         "B", "hard",
         "Because triggers fire invisibly to the application code, cascading trigger logic can be surprising to debug.",
         "Triggers"),
        ("One benefit of moving logic into a stored procedure is:",
         "It eliminates the need for any indexes",
         "Fewer network round-trips, since multiple steps run together inside the database",
         "It automatically normalizes the schema",
         "It removes the need for transactions",
         "B", "easy",
         "Instead of the app sending several queries back and forth, one CALL runs the whole block server-side.",
         "Stored procedures"),
        ("A trigger's logic can reasonably include a condition so it:",
         "Fires for every single column change on the table, with no way to narrow it",
         "Only acts when specific relevant columns actually changed",
         "Can never reference the old or new row values",
         "Only works on the primary key column",
         "B", "medium",
         "Most databases let a trigger inspect OLD/NEW row values and act conditionally rather than unconditionally.",
         "Triggers"),
    ],
    "window-functions": [
        ("The key difference between a window function and GROUP BY is that a window function:",
         "Always runs slower",
         "Keeps every input row in the output, instead of collapsing rows into groups",
         "Can only be used with COUNT",
         "Requires a subquery",
         "B", "easy",
         "GROUP BY reduces rows down to one per group; a window function attaches a computed value to every row.",
         "What is a window function"),
        ("PARTITION BY inside OVER() is used to:",
         "Sort the entire result set",
         "Divide rows into groups the window function calculates within, without collapsing them",
         "Delete duplicate rows",
         "Create a new table",
         "B", "medium",
         "Think of it like GROUP BY for the window function's calculation only — the rows themselves stay ungrouped.",
         "PARTITION BY"),
        ("With tied scores, RANK() compared to ROW_NUMBER() will:",
         "Give ties the same number, then skip the next rank number(s)",
         "Always assign unique numbers regardless of ties",
         "Throw an error on any tie",
         "Ignore ties completely and pick one row",
         "A", "medium",
         "RANK reflects the tie by reusing a number, then jumping ahead to account for how many rows shared it.",
         "ROW_NUMBER, RANK, DENSE_RANK"),
        ("DENSE_RANK differs from RANK in that after a tie, it:",
         "Skips the same number of ranks as RANK does",
         "Does not skip any rank numbers — the next rank is always one higher",
         "Restarts numbering from 1", "Cannot be used with PARTITION BY",
         "B", "medium",
         "DENSE_RANK keeps the ranking sequence tight, with no gaps after ties.",
         "ROW_NUMBER, RANK, DENSE_RANK"),
        ("To compute a running total of sales ordered by date, you need:",
         "SUM(amount) with no OVER() clause at all",
         "SUM(amount) OVER (ORDER BY order_date)",
         "GROUP BY order_date only",
         "COUNT(amount) OVER (PARTITION BY order_date)",
         "B", "medium",
         "Adding ORDER BY inside OVER() makes the aggregate cumulative, following that row order.",
         "Running totals"),
        ("In logical query processing, window functions are evaluated:",
         "Before the WHERE clause is applied",
         "After WHERE and GROUP BY, but before the final ORDER BY",
         "Before the FROM clause", "Only inside CREATE TABLE statements",
         "B", "hard",
         "By the time a window function runs, rows have already been filtered and grouped — it works on what's left.",
         "What is a window function"),
        ("A classic use case for ROW_NUMBER() with PARTITION BY is:",
         "Deleting an entire table",
         "Finding the top N rows within each group, e.g. top 3 earners per department",
         "Combining two unrelated tables",
         "Adding a new column permanently",
         "B", "medium",
         "Partition by the group, order by the ranking criteria, then filter to row numbers 1 through N.",
         "PARTITION BY"),
        ("Can a window function be referenced directly inside a WHERE clause?",
         "Yes, always", "No — it must be wrapped in a subquery or CTE and filtered there instead",
         "Only with PARTITION BY omitted", "Only for ROW_NUMBER specifically",
         "B", "hard",
         "Window functions are computed in the SELECT phase, which runs after WHERE — so WHERE can't see their result yet.",
         "What is a window function"),
    ],
    "er-modeling": [
        ("A many-to-many relationship is typically implemented with:",
         "A single shared foreign key column",
         "A junction (associative) table holding foreign keys to both sides",
         "A CHECK constraint", "A view",
         "B", "easy",
         "Neither table alone can hold a clean list of the other side, so a middle table pairs them row by row.",
         "Many-to-many via a junction table"),
        ("Which constraint ensures a column can never be left empty?",
         "UNIQUE", "CHECK", "NOT NULL", "DEFAULT",
         "C", "easy",
         "NOT NULL rejects any row that tries to leave that column unspecified.",
         "Constraints"),
        ("A UNIQUE constraint differs from a PRIMARY KEY in that a table can:",
         "Have many UNIQUE constraints, but only one PRIMARY KEY",
         "Have many PRIMARY KEYs, but only one UNIQUE constraint",
         "Never have both on the same table",
         "Only use UNIQUE on numeric columns",
         "A", "medium",
         "A table has exactly one primary key, but can add UNIQUE constraints to as many other columns as needed.",
         "Constraints"),
        ("A CHECK constraint like `CHECK (price > 0)` is used to:",
         "Automatically generate a price if none is given",
         "Reject any row where the condition would be false",
         "Index the price column", "Create a foreign key on price",
         "B", "medium",
         "CHECK enforces a custom rule at write time — the row simply isn't allowed to violate it.",
         "Constraints"),
        ("A real-world example of a 1:1 relationship is:",
         "One student enrolled in many courses",
         "One person having exactly one passport record",
         "One department having many employees",
         "One product appearing in many orders",
         "B", "medium",
         "Each side has exactly one matching counterpart — that's the signature of a one-to-one relationship.",
         "Cardinality"),
        ("\"One department has many employees, but each employee belongs to one department\" describes:",
         "A many-to-many relationship", "A one-to-one relationship",
         "A one-to-many relationship", "No relationship at all",
         "C", "easy",
         "One side (department) can relate to many rows on the other side (employees) — that's 1:N.",
         "Cardinality"),
        ("Storing a student's courses as `'Math, Physics, Chemistry'` in one column, instead of a junction table, mainly violates:",
         "The UNIQUE constraint",
         "1NF, since the column no longer holds a single atomic value",
         "The FOREIGN KEY constraint",
         "Nothing — it's a valid alternative design",
         "B", "hard",
         "A comma-separated list packs multiple values into one column, which breaks the atomic-value rule of 1NF.",
         "Many-to-many via a junction table"),
        ("A DEFAULT constraint is used to:",
         "Automatically supply a value when a column is left unspecified on insert",
         "Prevent a column from ever changing after insert",
         "Force a column to be unique",
         "Delete rows automatically after some time",
         "A", "easy",
         "DEFAULT fills in a fallback value only when the insert doesn't explicitly provide one.",
         "Constraints"),
    ],
    "dbms-architecture": [
        ("The main purpose of the three-schema architecture is to:",
         "Make databases run faster",
         "Separate physical storage, logical structure, and user views into distinct levels",
         "Enforce foreign key constraints",
         "Replace the need for SQL",
         "B", "easy",
         "Each level handles one concern: how data is stored, how it's logically structured, and how users see it.",
         "The three-schema architecture"),
        ("Which schema level is what an individual application or user actually interacts with?",
         "Internal schema", "Conceptual schema", "External schema", "Physical schema",
         "C", "medium",
         "The external schema is the tailored view — often a subset — that a specific user or app sees.",
         "The three-schema architecture"),
        ("Physical data independence means:",
         "You can change the conceptual schema without touching any application",
         "You can change how data is physically stored without changing the conceptual schema",
         "Applications never need a database connection", "Data is never stored on disk",
         "B", "medium",
         "This is about insulating the logical schema from changes in file organization, indexing, or storage location.",
         "Data independence"),
        ("Logical data independence means:",
         "You can change the conceptual schema without breaking the external schemas built on it",
         "You can change the physical storage without any code changes at all",
         "The database has no schema at all",
         "SQL queries never need a FROM clause",
         "A", "hard",
         "It insulates views and applications from changes to the underlying logical table structure — a harder guarantee than physical independence.",
         "Data independence"),
        ("In the relational model, data is represented as:",
         "A tree of parent-child records",
         "Relations: tables of tuples (rows) and attributes (columns)",
         "A single flat file", "A graph of arbitrary connections",
         "B", "easy",
         "The relational model's core unit is the relation — what SQL calls a table.",
         "The relational model"),
        ("In the hierarchical data model, each child record can have:",
         "Multiple parents", "Exactly one parent",
         "No parent, ever", "An unlimited number of parents, like a network model",
         "B", "medium",
         "That's the defining constraint of a tree structure — one parent per child, unlike the network model.",
         "Alternative data models"),
        ("The network data model improves on the hierarchical model by allowing:",
         "A record to have multiple parents, forming a graph instead of a strict tree",
         "Data to be stored without any structure at all",
         "SQL to be used for the first time",
         "Automatic normalization",
         "A", "medium",
         "Generalizing from a tree to a graph lets a record participate in more than one parent relationship.",
         "Alternative data models"),
        ("A practical benefit of physical data independence is that a DBA can:",
         "Add an index or change storage format without rewriting application queries",
         "Skip writing a conceptual schema entirely",
         "Avoid ever needing backups", "Bypass SQL entirely",
         "A", "hard",
         "Applications talk to the conceptual schema, so storage-level changes underneath it stay invisible to them.",
         "Data independence"),
    ],
    "indexing-structures": [
        ("A heap (unordered) file organization trades off:",
         "Fast search, slow inserts", "Fast inserts, slow full-table search",
         "Fast inserts and fast search, with no downsides", "It cannot be used for tables at all",
         "B", "easy",
         "New records go wherever there's room, which is quick, but finding a specific one means scanning everything.",
         "File organization methods"),
        ("A sequential (sorted) file organization is especially good for:",
         "Random single-record lookups only",
         "Range queries, since matching records are already stored together in order",
         "Frequent random inserts in the middle of the file",
         "Storing unstructured binary data",
         "B", "medium",
         "Because rows are physically ordered by key, a range scan just reads a contiguous stretch of the file.",
         "File organization methods"),
        ("Relational databases overwhelmingly use B+ trees rather than plain B-trees for indexes because:",
         "B+ trees are simpler to implement",
         "B+ tree leaves are linked together, making range scans efficient",
         "B-trees can't store more than 100 keys",
         "B+ trees don't require any disk I/O",
         "B", "medium",
         "Once you reach the right leaf, you can walk the linked list of leaves instead of re-traversing the tree.",
         "B-tree vs. B+ tree"),
        ("A key structural difference between a B-tree and a B+ tree is that a B-tree stores data pointers:",
         "Only in the root node",
         "At every node, internal and leaf alike, while a B+ tree stores them only at the leaves",
         "Nowhere — B-trees don't store data pointers",
         "Only outside the tree structure entirely",
         "B", "hard",
         "A B+ tree's internal nodes hold only routing keys; the actual data pointers live exclusively at the leaf level.",
         "B-tree vs. B+ tree"),
        ("How many clustered indexes can a single table have?",
         "As many as needed", "Exactly one",
         "Exactly two", "Zero, clustered indexes don't exist in SQL",
         "B", "easy",
         "Since a clustered index defines the physical row order, and a table can only be physically ordered one way.",
         "Clustered vs. non-clustered index"),
        ("A clustered index differs from a non-clustered index in that it:",
         "Is always slower to query",
         "Determines the actual physical storage order of the table's rows",
         "Can only be created on primary keys",
         "Never improves query performance",
         "B", "medium",
         "Non-clustered indexes are separate structures with pointers back to rows; a clustered index IS the row order.",
         "Clustered vs. non-clustered index"),
        ("A hash index is the best choice for a query that:",
         "Filters with `price BETWEEN 10 AND 50`",
         "Filters with an exact match, like `WHERE id = 42`",
         "Sorts results with ORDER BY", "Needs to scan the whole table",
         "B", "medium",
         "Hashing scrambles key order, so it excels at '=' lookups but gives no help at all for ranges.",
         "Hash indexes"),
        ("Why can't a hash index efficiently support `WHERE price > 100`?",
         "Hash indexes don't support the price column",
         "The hash function destroys the original ordering of the keys",
         "Hash indexes can only be built on primary keys",
         "It actually can, just as efficiently as a B+ tree",
         "B", "hard",
         "A hash maps each key to a scattered bucket location, so there's no way to walk 'in order' through the results.",
         "Hash indexes"),
    ],
    "concurrency-recovery": [
        ("During the growing phase of Two-Phase Locking, a transaction:",
         "Can only release locks, never acquire new ones",
         "Can acquire new locks, but cannot release any yet",
         "Cannot do anything at all", "Must commit immediately",
         "B", "easy",
         "The growing phase is all about accumulating the locks the transaction will need.",
         "Two-Phase Locking (2PL)"),
        ("Once a transaction under 2PL releases its first lock, it:",
         "Enters the shrinking phase and cannot acquire any new locks",
         "Must immediately release every other lock too",
         "Can freely alternate between acquiring and releasing locks",
         "Is automatically rolled back",
         "A", "medium",
         "That first release marks the switch from growing to shrinking — no new locks are allowed after that point.",
         "Two-Phase Locking (2PL)"),
        ("Does following Two-Phase Locking guarantee a transaction schedule is free of deadlocks?",
         "Yes, 2PL makes deadlocks impossible",
         "No — 2PL guarantees serializability, but deadlocks can still occur",
         "Only if there's exactly one transaction running", "Only in read-only transactions",
         "B", "medium",
         "Two transactions can still each be waiting on a lock the other holds — 2PL doesn't prevent that scenario.",
         "Two-Phase Locking (2PL)"),
        ("Under timestamp ordering concurrency control, a transaction that would violate timestamp order is:",
         "Allowed to proceed anyway", "Aborted and restarted with a new timestamp",
         "Given priority over the other transaction", "Permanently blocked forever",
         "B", "medium",
         "Rather than blocking like lock-based methods, timestamp ordering resolves conflicts by restarting the violator.",
         "Timestamp ordering"),
        ("Optimistic concurrency control checks for conflicts:",
         "Before the transaction starts", "Continuously while the transaction runs",
         "At commit time, via a validation phase", "Never — it assumes no conflicts exist",
         "C", "medium",
         "Transactions run freely first, and only get validated for conflicts right before committing.",
         "Optimistic concurrency control"),
        ("Optimistic concurrency control tends to perform best when:",
         "Conflicts between transactions are rare",
         "Conflicts between transactions are extremely frequent",
         "Only one transaction ever runs at a time", "The database has no indexes",
         "A", "easy",
         "With few conflicts, avoiding lock overhead pays off; frequent conflicts would cause many wasted retries instead.",
         "Optimistic concurrency control"),
        ("Write-ahead logging requires that:",
         "Changes are applied to the data first, logged afterward",
         "A record of the change is written to the log before it's applied to the actual data",
         "Logs are optional and only used for debugging",
         "Only committed transactions are ever logged",
         "B", "medium",
         "The log has to reflect the change before it happens, so recovery can trust it even if a crash interrupts the write.",
         "Log-based recovery"),
        ("After a crash, log-based recovery uses the log to:",
         "Delete all data and start over",
         "Redo the effects of committed transactions and undo uncommitted ones",
         "Only redo transactions, never undo anything",
         "Restore the database from an unrelated backup file",
         "B", "hard",
         "Committed work must be preserved (redo), while any partial, uncommitted work must be rolled back (undo).",
         "Log-based recovery"),
    ],
}
