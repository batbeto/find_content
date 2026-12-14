---
name: "biblioteca-central"
description: "Use before building any feature in any of Adalberto's projects: checks the central library of reusable code and decides between reusing, adapting or proposing something new."
---

# Central library — reuse before creating

Adalberto keeps a library of reusable components, functions and modules for all projects.
Goal: spend fewer tokens and less time, avoid duplicated code and keep the same standard across projects.

## Where it lives
- On his computer: `C:\Users\Adalberto\Projects\biblioteca` (connected Projects folder).
- Catalogue: `README.md` (always start there). Rules: `COMO-USAR.md`. Pending: `CANDIDATOS.md`. Versions: `CHANGELOG.md`.
- In a cloud session, read the catalogue through the computer folder access (list and copy only the files you need). If the computer is not reachable, say so and ask before building from scratch.

## Before building any feature
1. Read the library `README.md` and search by **need** (column "Palavras para busca"), not only by name.
2. It exists? **Reuse** it as is: copy the file (JS), reference the project (.NET) or include the SQL. Read only the file you will use.
3. It partly fits? **Adapt through parameters** (option, callback, configuration). Do not copy and change its internals. If the adaptation helps other projects, propose bringing it back to the library.
4. It does not exist? Build it in the project **already generic** (no client name, texts and rules as parameters, with a test) and, when done, propose adding it to `CANDIDATOS.md`.
5. **Nothing enters the library without Adalberto's approval.** Ask, showing what it is, where it came from and why it is reusable.

## When adding something approved
- File in the right folder (`js/`, `dotnet/`, `sql/postgres/`, `ferramentas/`), with a header: purpose, example, origin, limits.
- Automated test alongside (`node --test js/testes/*.test.js`, `dotnet test dotnet/Biblioteca.slnx`, SQL test on a throwaway database).
- A line in the catalogue and in `CHANGELOG.md`. Broke compatibility: bump the major version and explain the migration.

## Principles
- Do not recreate structures that already exist. Do not rewrite working code in a project just to use the library unless he asks.
- Prefer simple and small. No new dependency without need.
- Brazilian Portuguese in code names and user-facing messages.
- Standards for all projects: nothing is deleted (deactivate instead), IDs start at 0, readable code PREFIXO-000000, optimistic locking, secrets never in plain text, and everything an AI changes stays provisional until a person confirms it.

## When answering
Say in one line what was reused from the library and what was created new (and whether it became a candidate awaiting approval).