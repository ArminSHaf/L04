# Bug reports for exercise4.py

Line: 4  
Problem: Hardcoded admin password in constant  
Example: ADMIN_PASSWORD = "admin123"; actual="admin123"; expected=dynamic from environment  
Fix: ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "")

Line: 14  
Problem: SQL injection vulnerability via string formatting  
Example: find_user(db, "x' OR '1'='1"); actual=SELECT * FROM users WHERE username = 'x' OR '1'='1'; expected=protected with parameterization  
Fix: def find_user(db, username): return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
