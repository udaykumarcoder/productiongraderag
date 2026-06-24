python -m venv .venv --without-pip

# Windows
.venv\Scripts\activate

create this files and folders
agentic-rag/
│
├── .gitignore
├── README.md
├── pyproject.toml
├── .env.example
│
├── src/
│   └── main.py
│
└── tests/


add this in .gitignore file
.venv/
__pycache__/
.pytest_cache/
.env

Inside pyproject.toml 
write this
[project]
name="rag"
version="0.1.0"
requires-python = ">=3.12,<3.13"
dependencies=[]

The version 0.1.0 follows Semantic Versioning (SemVer), which uses the format:

MAJOR.MINOR.PATCH

So:

version = "0.1.0"

means:

0 → Major version
1 → Minor version
0 → Patch version


Now create src/main.py

FastAPI is a Python web framework that exposes your application's functionality as HTTP APIs so users and other systems can interact with it.

Flask is a lightweight Python web framework for building web applications and APIs, but we chose FastAPI because it provides built-in async support, automatic validation, and Swagger documentation which are ideal for production AI/RAG systems.

FastAPI = Python framework that exposes our application as APIs.
ASGI (Asynchronous Server Gateway Interface) = Standard connecting async Python apps and web servers.
Uvicorn = Most popular ASGI server for FastAPI, runs on asyncio.The most common ASGI server used to run FastAPI in production.
Hypercorn = Alternative ASGI server supporting asyncio and Trio; Trio is mainly used in distributed/network systems for safer task management.

winget install Astral-sh.uv                                                                                 

we install uv as like i dont want to update pyproject.toml dependencies manually insteas uv would do it
uv add "fastapi[standard]>=0.115.12" "uvicorn>=0.34.0"  example how we install packages and use


logging.basicConfig(...) = Configures logging once for the entire application.

level=logging.INFO = Show INFO, WARNING, ERROR, and CRITICAL logs (hide DEBUG logs).

%(asctime)s, %(name)s, %(levelname)s, %(message)s = Automatically insert timestamp, file/logger name, log level, and your message into every log.

logger = logging.getLogger(__name__)-----"Give me a logging object for this file."



from contextlib import asynccontextmanager
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan for the API.
    """
    logger.info("Starting RAG API...")

so this is for start yield shutdown stuff for fastapi


so first in it we need settings and loading confiugration so first create src/config.py file

in config.py we using pydantic and installing pydantic and pydantic settings 
uv add "pydantic==2.11.3" "pydantic-settings==2.8.1"
pydantic = Validate data
pydantic-settings = Load application configuration from .env and environment variables using Pydantic models
uv add "pydantic>=2.11.3" "pydantic-settings>=2.8.1"



**10-line shortest summary (reason-focused):**

1. `os`, `Path` → handle files and paths safely.
2. `Literal` → restrict values to specific choices.
3. `Field`, `field_validator` → define and validate settings.
4. `BaseSettings` → load configuration from environment variables.
5. `PROJECT_ROOT` → locate the project folder reliably.
6. `ENV_FILE_PATH` → find the `.env` file using an absolute path.
7. `BaseConfigSettings` → avoid repeating settings configuration.
8. `env_file`, `extra="ignore"` → load `.env` and ignore unrelated variables.
9. `frozen=True` → keep configuration read-only at runtime.
10. `env_nested_delimiter="__"`, `case_sensitive=False` → support nested settings and flexible variable naming.  REDIS__HOST=localhost  --- REDIS.HOST=localhost


so after baseconfigsettings i discovered logical next class to be created is arxivsettings but the variables value coming from to understand in real first i need to understand how it is created