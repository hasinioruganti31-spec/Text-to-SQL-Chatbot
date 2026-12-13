import re
import sqlite3

# Validate SQL query
def validate_sql(sql):

    query = sql.strip()

    # Remove trailing semicolon
    query = query.rstrip(";").strip()

    # Allow only SELECT or WITH queries
    if not re.match(r"^(SELECT|WITH)\b", query, re.IGNORECASE):

        raise ValueError(
            "Only SELECT queries are allowed."
        )

    # Reject multiple SQL statements
    if ";" in query:

        raise ValueError(
            "Multiple SQL statements are not allowed."
        )

    return query


# Execute read-only SQL
def execute_sql(sql, db_path):

    query = validate_sql(sql)

    conn = sqlite3.connect(
        f"file:{db_path}?mode=ro",
        uri=True
    )

    # Additional database-level protection
    conn.execute("PRAGMA query_only = ON")

    # Block database modifications and dangerous operations
    def authorizer(action, arg1, arg2, database, source):

        blocked_actions = {
            sqlite3.SQLITE_INSERT,
            sqlite3.SQLITE_UPDATE,
            sqlite3.SQLITE_DELETE,
            sqlite3.SQLITE_CREATE_INDEX,
            sqlite3.SQLITE_CREATE_TABLE,
            sqlite3.SQLITE_CREATE_VIEW,
            sqlite3.SQLITE_DROP_INDEX,
            sqlite3.SQLITE_DROP_TABLE,
            sqlite3.SQLITE_DROP_VIEW,
            sqlite3.SQLITE_ALTER_TABLE,
            sqlite3.SQLITE_ATTACH,
            sqlite3.SQLITE_DETACH,
            sqlite3.SQLITE_PRAGMA
        }

        if action in blocked_actions:
            return sqlite3.SQLITE_DENY

        return sqlite3.SQLITE_OK

    try:

        conn.set_authorizer(authorizer)

        cursor = conn.execute(query)

        columns = [item[0] for item in cursor.description]

        rows = cursor.fetchmany(500)

        return columns, rows

    finally:

        conn.close()
