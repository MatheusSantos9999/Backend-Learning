# Backend-Learning

Personal study repository documenting my learning path in programming and backend development — from core logic and Python fundamentals through object-oriented programming, file/JSON handling, standard and data libraries, networking with sockets, and SQLAlchemy, alongside an initial exploration of C++.

> **Português (PT-BR):** Repositório pessoal de estudos que registra minha evolução na programação e no desenvolvimento backend — desde lógica básica e fundamentos de Python até POO, manipulação de arquivos e JSON, bibliotecas, redes com sockets e SQLAlchemy, além de um contato inicial com C++.

For an applied backend project built from scratch using these fundamentals (PostgreSQL, domain modeling, idempotency, and automated tests), see **[PyLedger](https://github.com/MatheusSantos9999/pyledger)**.

---

## Repository Structure

```text
Backend-Learning/
├── Python-Learning/
│   ├── 01-basics/                   # Syntax, types, arithmetic, string slicing & methods (35 exercises)
│   ├── 02-conditionals/             # Branching logic with if / elif / else (20 exercises)
│   ├── 03-loops/                    # Iteration and control flow with for / while (28 exercises)
│   ├── 04-data-structures/          # Tuples, lists, nested lists, dictionaries, and matrices (24 exercises + 3 notes)
│   ├── 05-functions/                # Functions, return values, scope, *args, **kwargs (11 exercises + 2 notes)
│   ├── 06-modules-and-packages/     # Modularization, imports, and custom packages (6 mini-projects)
│   ├── 07-error-handling/           # Exceptions, try / except / else / finally, input validation (4 projects + 1 note)
│   ├── 08-oop/                      # Four OOP pillars + rich CLI formatting notes
│   │   ├── 01-class-and-object/
│   │   ├── 02-abstraction-and-inheritance/
│   │   ├── 03-encapsulation/
│   │   ├── 04-polymorphism/
│   │   └── notes_12_rich_library_overview/
│   ├── 09-file-handling/            # Context managers (`with`) and file I/O modes (r, w, a)
│   ├── 10-json-and-serialization/   # JSON read/parse/write, custom encoders, HTTP JSON request, and `jlogin` CLI auth demo
│   ├── 11-libraries/                # Practice with faker, math, num2words, numpy, os, pandas, pickle, random, and time
│   ├── 12-networking-and-sockets/   # Client-server communication with TCP, UDP, and a multithreaded TCP server
│   ├── 13-sqlalchemy/               # Engine, textual SQL, transactions, metadata/models, Core & ORM CRUD, relationships & loader strategies
│   ├── 14-collections/              # Python standard library container datatypes (defaultdict, Counter, deque, namedtuple, ChainMap)
│   └── 15-pytest/                   # Automated testing with pytest (Get Started, assertions, raises, ExceptionGroup, approx, xfail, parametrize)
└── Cpp-Learning/                    # Early-stage C++ fundamentals (paused for now — see note below)
    ├── 01-hello-world/
    ├── 02-language-standard/
    ├── 03-first-program/
    ├── 04-assign-values/
    ├── 05-input-output/
    ├── 06-functions/
    ├── 07-function-declaration/
    ├── 08-doubled-function/
    ├── 09-calculator/
    ├── 10-debugging-basics/
    ├── 11-debugging-call-stack/
    ├── 12-debug-exercise-01/
    └── 13-debug-exercise-02/
```

---

## Note on C++ (`Cpp-Learning/`)

I started studying C++ (following introductory material on basic syntax, variable initialization, I/O, functions, forward declarations, and call-stack debugging) and am currently at an **early stage**.

I decided to **pause C++ for now** to focus on building depth in a single primary backend stack (**Python + PostgreSQL**), since learning C++ in parallel was taking a significant portion of my study time. The exercises completed so far are kept here as part of my learning timeline.

> **PT-BR:** Iniciei os estudos em C++ em estágio inicial (sintaxe básica, inicialização de variáveis, entrada/saída, funções e debugging). Optei por pausar C++ por enquanto para focar em uma única stack principal (Python + PostgreSQL), já que o estudo paralelo estava consumindo bastante tempo. Os exercícios feitos até aqui ficam registrados como parte da minha trajetória.

---

## Conventions

- **Code in English:** File names, directory names, identifiers, inline comments, and console prompts are written in English.
- **Bilingual Documentation:** Docstrings (Python) and function header comments (C++) include both **English** and **Portuguese (PT-BR)** descriptions.
- **Clean Source Tracking:** Compiled binaries (`.exe`, `.o`), IDE project/settings files (`.cbp`, `.layout`, `.vscode`), caches (`__pycache__`), archives (`.zip`), serialized `.pkl` artifacts, and local runtime credentials are excluded via `.gitignore`.

---

## Current Study Roadmap

- [x] Python Core (syntax, control flow, data structures, functions, modules/packages, error handling, OOP)
- [x] File I/O, JSON serialization, standard & data libraries (`os`, `numpy`, `pandas`, `pickle`), and Sockets (TCP/UDP)
- [x] PostgreSQL fundamentals and relational modeling (applied in [PyLedger](https://github.com/MatheusSantos9999/pyledger))
- [x] SQLAlchemy 2.0 (Core & ORM CRUD, sessions, relationships, and loader strategies)
- [x] Alembic (schema migrations, `--autogenerate`, `upgrade`/`downgrade`, `alembic check` — applied in [PyLedger](https://github.com/MatheusSantos9999/pyledger))
- [x] `collections` (`defaultdict`, `Counter`, `deque`, `namedtuple`, and `ChainMap`)
- [ ] **In progress:** `pytest` (Get Started + Assertions/Exceptions completed; next: fixtures, `conftest.py`, `parametrize`, `monkeypatch`)
- [ ] **Next:** FastAPI, JWT Authentication, Docker, Redis, CI/CD, and applied AI / automation (`n8n` & LLM integrations)

---

## Running Examples

### Standalone Python scripts

```bash
python Python-Learning/01-basics/exercise_01_hello_world.py
```

### Packaged OOP exercises (folders with `__main__.py`)

```bash
python Python-Learning/08-oop/03-encapsulation/exercise_143_secret_diary_oop
```

### C++ exercises (requires `g++` or compatible C++17 compiler)

```bash
g++ -std=c++17 Cpp-Learning/01-hello-world/main.cpp -o hello_world
./hello_world
```

*(Optional third-party Python packages used in specific modules: `rich`, `pwinput`, `requests`, `faker`, `num2words`, `numpy`, `pandas`, `openpyxl`, `sqlalchemy`, `pytest`.)*
