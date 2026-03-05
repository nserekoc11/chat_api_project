# database.py - Code Documentation

## 📄 File Information

- **Location:** `database.py`
- **Language:** Python
- **Lines of Code:** 23
- **Purpose:** cursor.execute(''' CREATE TABLE IF NOT EXISTS users ( id INTEGER PRIMARY KEY AUTOINCREMENT,

---

## 📋 Overview

This file is a Python module that contains various functionality. Below is a detailed breakdown of all the functions and classes defined in this file.

---

## 🔧 Components

### Functions & Classes


#### `init_db` (Function)
- **Line:** 3


---

## 📝 Code Preview (First 30 lines)

```python
import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT 
        )
    ''')

    #create messages table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_id INTEGER,
            message TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)
    ''')
    conn.commit()
    conn.close()
```

---

## 💡 Key Concepts

- **Language:** Python
- **File Type:** Source Code
- **Complexity:** Low

---

## 🔗 Dependencies

Check the imports and dependencies at the top of this file to understand what external libraries are used.

---

## 📚 Related Files

Other files in this project may depend on or be related to this file. Check other documentation files to understand the complete picture.

---

*Documentation generated automatically by README Bot*
