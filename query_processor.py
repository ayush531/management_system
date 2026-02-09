"""
Intelligent Query Processor
Converts natural language queries to SQL and executes them safely.
Supports English and Hinglish queries.
"""

import re
from database import get_connection

class QueryProcessor:
    def __init__(self):
        self.keywords_students = ['student', 'students', 'cse', 'it', 'ece', 'me', 'civil']
        self.keywords_employees = ['employee', 'employees', 'staff', 'salary']
        self.keywords_filter = ['department', 'dept', 'year', 'joining', 'salary', 'filter', 'by']
        self.keywords_action = ['show', 'dikhao', 'list', 'count', 'total', 'highest', 'lowest', 'report', 'export']

    def parse_query(self, user_input):
        """Parse natural language query and return table, filters, and action"""
        query_lower = user_input.lower()
        
        # Detect if query is about students or employees
        table = 'students' if any(kw in query_lower for kw in self.keywords_students) else None
        if any(kw in query_lower for kw in self.keywords_employees):
            table = 'employees'
        
        if not table:
            return None, "Could not determine if you're asking about students or employees. Please clarify."
        
        # Detect action
        action = 'select'
        if 'count' in query_lower or 'total' in query_lower or 'kitne' in query_lower:
            action = 'count'
        elif 'highest' in query_lower or 'maximum' in query_lower or 'zyada' in query_lower:
            action = 'max'
        elif 'lowest' in query_lower or 'minimum' in query_lower or 'kam' in query_lower:
            action = 'min'
        elif 'report' in query_lower or 'summary' in query_lower:
            action = 'report'
        
        # Extract filters
        filters = self.extract_filters(user_input, table)
        
        return {
            'table': table,
            'action': action,
            'filters': filters,
            'original_query': user_input
        }, None

    def extract_filters(self, query, table):
        """Extract filtering criteria from query"""
        query_lower = query.lower()
        filters = {}
        
        if table == 'students':
            # Filter by department
            if 'cse' in query_lower:
                filters['department'] = 'CSE'
            elif 'it' in query_lower:
                filters['department'] = 'IT'
            elif 'ece' in query_lower:
                filters['department'] = 'ECE'
            elif 'me' in query_lower:
                filters['department'] = 'ME'
            elif 'civil' in query_lower:
                filters['department'] = 'Civil'
            
            # Filter by year
            if '1st' in query_lower or 'first' in query_lower or 'ek' in query_lower:
                filters['year'] = 1
            elif '2nd' in query_lower or 'second' in query_lower or 'do' in query_lower:
                filters['year'] = 2
            elif '3rd' in query_lower or 'third' in query_lower or 'teen' in query_lower:
                filters['year'] = 3
            elif '4th' in query_lower or 'fourth' in query_lower or 'char' in query_lower:
                filters['year'] = 4
        
        elif table == 'employees':
            # Filter by department
            if any(dept in query_lower for dept in ['cse', 'it', 'ece', 'me', 'civil', 'hr', 'finance']):
                for dept in ['cse', 'it', 'ece', 'me', 'civil', 'hr', 'finance']:
                    if dept in query_lower:
                        filters['department'] = dept.upper()
                        break
        
        return filters

    def build_sql(self, parsed):
        """Build SQL query from parsed data"""
        table = parsed['table']
        action = parsed['action']
        filters = parsed['filters']
        
        base_columns = {
            'students': 'id, name, email, department, year, phone',
            'employees': 'id, name, email, department, salary, joining_date'
        }
        
        # Build WHERE clause
        where_conditions = []
        params = []
        for col, val in filters.items():
            where_conditions.append(f"{col} = ?")
            params.append(val)
        
        where_clause = " WHERE " + " AND ".join(where_conditions) if where_conditions else ""
        
        if action == 'select':
            sql = f"SELECT {base_columns[table]} FROM {table}{where_clause}"
        elif action == 'count':
            sql = f"SELECT COUNT(*) FROM {table}{where_clause}"
        elif action == 'max':
            col = 'salary' if table == 'employees' else 'year'
            sql = f"SELECT * FROM {table} ORDER BY {col} DESC LIMIT 1"
        elif action == 'min':
            col = 'salary' if table == 'employees' else 'year'
            sql = f"SELECT * FROM {table} ORDER BY {col} ASC LIMIT 1"
        elif action == 'report':
            sql = f"SELECT department, COUNT(*) as count FROM {table} GROUP BY department"
        
        return sql, params

    def execute_query(self, user_input):
        """Execute the full query pipeline"""
        # Parse user input
        parsed, error = self.parse_query(user_input)
        if error:
            return {'success': False, 'message': error}
        
        # Build SQL
        sql, params = self.build_sql(parsed)
        
        # Execute safely
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(sql, params)
            
            if parsed['action'] == 'count':
                result = cursor.fetchone()
                count = result[0] if result else 0
                conn.close()
                return {
                    'success': True,
                    'title': f"Total {parsed['table']}",
                    'data': count,
                    'message': f"Total {parsed['table']}: {count}"
                }
            else:
                results = cursor.fetchall()
                conn.close()
                
                if not results:
                    return {
                        'success': True,
                        'title': f"No {parsed['table']} found",
                        'data': [],
                        'message': "No records found matching your criteria."
                    }
                
                return {
                    'success': True,
                    'title': f"{parsed['table'].title()} Results",
                    'data': results,
                    'action': parsed['action'],
                    'count': len(results)
                }
        
        except Exception as e:
            return {'success': False, 'message': f"Database error: {str(e)}"}

    def format_results(self, result):
        """Format results for display"""
        if not result['success']:
            return f"❌ Error: {result['message']}"
        
        title = result.get('title', 'Results')
        message = f"\n{'='*50}\n📊 {title}\n{'='*50}\n"
        
        if isinstance(result['data'], int):
            message += f"\n✅ {result['message']}\n"
        elif isinstance(result['data'], list):
            if result['data']:
                table = result['data']
                if result.get('action') in ['select']:
                    columns = ['ID', 'Name', 'Email', 'Department', 'Year/Salary', 'Phone/Date'] if 'students' in title.lower() else ['ID', 'Name', 'Email', 'Department', 'Salary', 'Joining Date']
                elif result.get('action') == 'report':
                    columns = ['Department', 'Count']
                else:
                    columns = [f"Col{i}" for i in range(len(table[0]))]
                
                message += "\n" + self._format_table(table, columns) + "\n"
            else:
                message += "\n✅ No records found.\n"
        
        message += f"{'='*50}\n"
        return message

    def _format_table(self, rows, columns):
        """Format data as a simple table"""
        col_widths = [max(len(str(col)), max(len(str(row[i])) for row in rows)) for i, col in enumerate(columns)]
        
        header = " | ".join(f"{col:<{col_widths[i]}}" for i, col in enumerate(columns))
        separator = "-+-".join("-" * w for w in col_widths)
        
        rows_str = "\n".join(
            " | ".join(f"{str(row[i]):<{col_widths[i]}}" for i in range(len(columns)))
            for row in rows
        )
        
        return f"{header}\n{separator}\n{rows_str}"


# Example usage
if __name__ == "__main__":
    processor = QueryProcessor()
    
    # Test queries
    test_queries = [
        "CSE department ke students dikhao",
        "Total students kitne hain?",
        "Highest salary wala employee kaun hai?",
        "3rd year ke students ki list",
        "Department-wise report banao",
        "Show all employees",
        "Count IT department students"
    ]
    
    for query in test_queries:
        print(f"\n🔍 Query: {query}")
        result = processor.execute_query(query)
        print(processor.format_results(result))
