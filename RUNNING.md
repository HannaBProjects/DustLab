# Run the web application locally

Run the following commands in PowerShell from the project folder. Python 3.10
or later is required. If the virtual environment already exists, skip its
creation.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a local user if you do not already have one:

```powershell
.\.venv\Scripts\python.exe -m app.create_user
```

Enter a username and password when prompted. The password will not appear
on screen as you type.

Set a session secret and allow the session cookie over HTTP for this local
development session, then start the server:

```powershell
$env:DUSTLAB_SESSION_SECRET = & .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(32))"
$env:DUSTLAB_HTTPS_ONLY = "0"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 and sign in. Press Ctrl+C in the terminal to stop
the server. The environment settings apply only to the current PowerShell
session; generating a new secret invalidates previous login sessions. Use a
stable secret and HTTPS in deployment.

The dashboard displays the latest reading from the local SQLite database. To
add a simulated reading without a sensor, open another PowerShell terminal in
the project folder and run:

```powershell
.\.venv\Scripts\python.exe -m app.add_sample 12.0
```

Refresh the dashboard to see the reading. Each command adds one record to
`data/dustlab_orm.sqlite3`; this local database is excluded from Git.

After signing in, the latest reading and history are also available at
`/api/measurements/latest` and `/api/measurements/history`. API documentation
is available at `/docs`.

This procedure starts the web application only. AWS deployment also uses
Mosquitto and the MQTT subscriber; its Docker Compose configuration refers to
server-specific paths and is not required for this local test.
