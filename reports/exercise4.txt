Line: 4
Problem: Admin credentials are embedded in source.
Example: The source contains a fixed password instead of reading configuration.
Fix: Read ADMIN_PASSWORD from the environment and reject missing configuration.

Line: 14
Problem: The query mixes user input into SQL text.
Example: The database call should receive a query and a separate parameter tuple.
Fix: Use a SQLite ? placeholder and bind the username separately.
