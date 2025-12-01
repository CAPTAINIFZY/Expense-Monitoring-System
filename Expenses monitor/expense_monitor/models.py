from db import get_connection

def add_expense(date, category, amount, description):
    """Adds a new expense to the database."""
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO expenses (date, category, amount, description)
                VALUES (?, ?, ?, ?)
            ''', (date, category, amount, description))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding expense: {e}")
            return False
        finally:
            conn.close()
    return False

def get_all_expenses(filters=None):
    """Retrieves all expenses, optionally filtered by date range or category."""
    conn = get_connection()
    if conn:
        try:
            query = "SELECT * FROM expenses"
            params = []
            conditions = []

            if filters:
                if 'category' in filters and filters['category']:
                    conditions.append("category = ?")
                    params.append(filters['category'])
                if 'start_date' in filters and filters['start_date']:
                    conditions.append("date >= ?")
                    params.append(filters['start_date'])
                if 'end_date' in filters and filters['end_date']:
                    conditions.append("date <= ?")
                    params.append(filters['end_date'])
            
            if conditions:
                query += " WHERE " + " AND ".join(conditions)
            
            query += " ORDER BY date DESC"

            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error retrieving expenses: {e}")
            return []
        finally:
            conn.close()
    return []

def get_expense_by_id(expense_id):
    """Retrieves a single expense by ID."""
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
            return cursor.fetchone()
        except Exception as e:
            print(f"Error retrieving expense: {e}")
            return None
        finally:
            conn.close()
    return None

def update_expense(expense_id, data):
    """Updates an existing expense."""
    conn = get_connection()
    if conn:
        try:
            # Construct update query dynamically based on provided data
            fields = []
            params = []
            for key, value in data.items():
                fields.append(f"{key} = ?")
                params.append(value)
            
            params.append(expense_id)
            query = f"UPDATE expenses SET {', '.join(fields)} WHERE id = ?"
            
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error updating expense: {e}")
            return False
        finally:
            conn.close()
    return False

def delete_expense(expense_id):
    """Deletes an expense by ID."""
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error deleting expense: {e}")
            return False
        finally:
            conn.close()
    return False

def get_summary_by_category():
    """Calculates total spent by category."""
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT category, SUM(amount) as total
                FROM expenses
                GROUP BY category
                ORDER BY total DESC
            ''')
            return cursor.fetchall()
        except Exception as e:
            print(f"Error generating summary: {e}")
            return []
        finally:
            conn.close()
    return []
