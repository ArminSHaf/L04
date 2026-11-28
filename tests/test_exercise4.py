import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
def test_r1_no_hardcoded_password():
    with open(exercise4.__file__) as f:
        assert 'admin123' not in f.read()


# bug report 2
def test_r2_sql_injection_vulnerability():
    # Create an in-memory SQLite database
    import sqlite3
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE users (username TEXT, email TEXT)')
    db.execute("INSERT INTO users VALUES ('alice', 'alice@example.com')")
    db.commit()

    # Test with a SQL injection payload
    result = find_user(db, "x' OR '1'='1")
    assert result is None  # Should be protected; injection should not return a user

    # Test normal lookup
    result = find_user(db, "alice")
    assert result is not None  # Should return the user row

    db.close()
