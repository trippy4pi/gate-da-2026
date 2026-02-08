# 🗄️ Day 6: DBMS & SQL (GATE DA)

> **Weightage**: ~8-10 Marks | **Key Focus**: Normalization, SQL Joins

---

## 1. ER Model & Relational Model
*   **Entity**: Real-world object (Student).
*   **Attribute**: Property (ID, Name).
*   **Relationship**: Association (Enrolled).
    *   **1:1**: One-to-One.
    *   **1:N**: One-to-Many.
    *   **M:N**: Many-to-Many.
*   **Keys**:
    *   **Primary Key**: Unique identifier. Not Null.
    *   **Foreign Key**: Links to another table's PK.

---

## 2. Normalization
Eliminating Redundancy.
*   **1NF**: Atomic values. (No multi-valued attributes).
*   **2NF**: 1NF + No Partial Dependency (All non-prime attributes depend on FULL candidate key).
*   **3NF**: 2NF + No Transitive Dependency (Non-prime $\to$ Non-prime is bad!).
*   **BCNF**: Stronger 3NF. For every FD $X \to Y$, $X$ must be a Super Key.

---

## 3. SQL (Structured Query Language)
*   **DML**: SELECT, INSERT, UPDATE, DELETE.
*   **DDL**: CREATE, ALTER, DROP.
*   **Joins**:
    *   **Inner Join**: Matches in both.
    *   **Left Join**: All from Left + Matches.
    *   **Cross Join**: Cartesian Product.

### Transaction Management (ACID)
*   **Atomicity**: All or Nothing.
*   **Consistency**: Database remains valid.
*   **Isolation**: Transactions don't interfere.
*   **Durability**: Changes are permanent.

**Conflict Serializability**: A schedule is conflict serializable if it can be transformed into a serial schedule by swapping non-conflicting operations. Checked using Precedence Graph (if Acyclic $\to$ Serializable).

---
### 🧪 Practice Question Tip
**Q**: Count rows in `A CROSS JOIN B` if A has 5 rows, B has 4 rows.
**Sol**: $5 \times 4 = 20$. Cartesian product multiplies row counts.
