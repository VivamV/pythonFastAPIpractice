

FastAPI
whats fastapi and uvicorn
pip install fastapi and uvicorn
In Node, Express does TWO things: Defines routes, Runs HTTP server
app.listen(3000)

In Python, these responsibilities are SPLIT 
FastAPI is:
Web framework
Routing
Validation
Dependency Injection
OpenAPI docs

FastAPI does NOT:
❌ Listen on ports
❌ Handle TCP connections

Uvicorn = Web Server
Uvicorn is:
ASGI server
Handles HTTP/WebSocket
Event loop (async)
Accepts requests
Calls your FastAPI app

Think:
Uvicorn ≈ Node.js HTTP server

command to run fastapi project,we cant do do just app.listen here like express as express has both framework and server combined into one
uvicorn main:app --reload

Breakdown:
Part	    Meaning
uvicorn	    ASGI server
main	    file name
app	        FastAPI instance
--reload	dev mode

What is ASGI? (Express users MUST know)
WSGI (Old Python)
Sync only
Like old PHP servers
ASGI (Modern Python)
Async support
WebSockets
Streaming
SSE

FastAPI = ASGI framework

pip show fastapi->to show where package is installed

if Uvicorn running on http://127.0.0.1:8000

swagger is also auto generated for fastapi at  http://127.0.0.1:8000/docs

pydantic is library for validation like zod was for express

Express app	        FastAPI app
app.get()	        @app.get()
req             	function params
res.json()	        return {}
Middleware	        Dependencies
Mongoose	        SQLAlchemy / Prisma-like ORM
Postman	            Swagger UI (auto)

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def root():
#     return {"msg": "Hello World"}

#express equivalent

const express = require("express");
const app = express();

app.get("/", (req, res) => {
  res.json({ msg: "Hello World" });
});

app.listen(3000);

