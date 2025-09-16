# Team Role Split

## Frontend (2 Members)

### User Portal (Employee Page) – Member 1
- Build the UI for employees to apply leave in plain English.
- Display leave history and current status (pending/approved/rejected).
- Ensure user-friendly design with validation and error prompts.

### HR/Admin Dashboard (Frontend) – Member 2
- Design dashboard to show leave statistics, trends, and analytics.
- Provide filtering (by employee, department, date range).
- Integrate with backend analytics module to display charts/graphs.

---

## Backend (3 Members)

### LangChain Integration – Member 3
- Implement NL → DB query conversion using LangChain agents.
- Handle intent recognition and query generation.
- Pass successful queries to the database module.

### Few-shot Learning Module – Member 4
- Implement fallback mechanism when LangChain fails.
- Use few-shot prompting to refine ambiguous queries.
- Maintain dataset of natural language examples mapped to queries.

### Database Schema & Notifications – Member 5
- Design and maintain database schema (Employee, Leave Requests, Approvals, Logs).
- Implement safe execution of queries with ORM tools.
- Set up notification system (Email/SMS/Web alerts) to inform managers.

