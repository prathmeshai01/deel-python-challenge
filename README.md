A Payment Matching API built using FastAPI that matches payment transactions with users based on transaction descriptions and name similarity. The application processes CSV-based user and transaction data, applies text matching logic, and returns relevant matches with confidence scores through RESTful APIs.
The project demonstrates clean API design, structured data handling, and practical use of FastAPI with automatic Swagger documentation.

The project is a FastAPI-based backend in which this happens.
-Match a transaction
-Find similar transactions using text
In which i used
-Python
-FastAPI
-Pandas
-RapidFuzz
-Sentence Transformers

"This project is built using the FastAPI framework in Python, with Uvicorn as the ASGI server"

HOW THE PROJECT WORKS?
-FastAPI → defines API routes and logic
-Uvicorn → runs the FastAPI application
-Pandas → handles CSV data processing

HOW I RUN THIS PROJECT?
-Open VS Code terminal
-Create a virtual environment Run command(python -m venv venv)
-then to activate it (venv\Scripts\activate)
-You will see [(venv) PS C:\Users\PRATHAMESH\Desktop\deel-python-challenge>] in the terminal
-Then Install dependencies if required FastAPI, uvicorn, pandas, sentence-transformers so put (pip install -r requirements.txt)
-After completing Installation Run the Server by using (uvicorn app.main:app --reload)
-Then you will see (Uvicorn running on http://127.0.0.1:8000)
-Then access the API Swagger UI 
-http://127.0.0.1:8000/docs open this in browser

This project demonstrates:
Clean FastAPI architecture
Real-world data processing
Text similarity techniques
API development best practices
