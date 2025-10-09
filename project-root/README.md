Run the server:

uvicorn app.main:app --reload

Server URL: [http://127.0.0.1:8000](http://127.0.0.1:8000)
Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

Example curl commands:

Insert a sick leave:

curl -X POST "[http://127.0.0.1:8000/process_query/](http://127.0.0.1:8000/process_query/)" 
-H "Content-Type: application/json" 
-d '{"query":"Add a sick leave for Alice from 2025-10-10 to 2025-10-12 for fever"}'

Show all leave records:

curl -X POST "[http://127.0.0.1:8000/process_query/](http://127.0.0.1:8000/process_query/)" 
-H "Content-Type: application/json" 
-d '{"query":"Show all leave records"}'

