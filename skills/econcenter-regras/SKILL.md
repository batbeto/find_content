---
name: "econcenter-regras"
description: "Business rules, database and screens of the Econcenter system (ultrasound clinic, C# .NET 10 + WPF/Blazor Hybrid + PostgreSQL). Use before creating or changing any screen, table, migration, query, installer or integration in this project."
---

# Econcenter — project rules

Management system for Econcenter, an ultrasound clinic in Caicó/RN. The team: the owner (Creuzelina, administrator), a doctor, a receptionist and a report assistant. The prototype approved by the client is in `docs/prototipo/*.dc.html` and is the **visual and behavioural reference** for every screen. When in doubt, follow the prototype. All UI text, messages and code identifiers stay in Brazilian Portuguese.

## Stack (approved — do not change)
- C# / .NET 10 LTS. Desktop app in WPF + Blazor Hybrid (`BlazorWebView`); screens are `.razor` components.
- PostgreSQL 16+ on the clinic's SERVIDOR computer, a single database accessed by several computers over the LAN.
- Npgsql (+ optional EF Core for screen queries). PDF reports with QuestPDF. DICOM images with fo-dicom.
- Cloud service (ASP.NET Core) only for the patient link and WhatsApp webhooks.
- Installers: Database Deployer (Implantador do Banco, server only) and Client Installer (Instalador do Cliente, each computer), in Inno Setup.

## Data rules (inviolable)
1. **Nothing is deleted.** Never use DELETE or TRUNCATE; the database blocks both by trigger and by permission. "Excluir" on screen means **Desativar** (`ativo = false`), and every record has a Desativar/Ativar button. Lists show only active rows, with a "mostrar desativados" option.
2. **IDs start at 0** and grow by 1, from a `SEQUENCE ... START WITH 0 MINVALUE 0`. If a write fails, that number is skipped; that is normal in PostgreSQL. Avoid `ON CONFLICT` in INSERT, because it also skips numbers: do the UPDATE first and insert only if it found no row.
3. **Readable unique code** in a database-generated column: `PREFIXO-000000`. Prefixes: PAC (patient), EX (exam), AT (visit), AT-000000-n (exam inside the visit), LD (report), MED (doctor), CV (insurer), GP (guide), LT (batch), REC (receipt), DSP (expense), USR (user), NF (invoice), IMG (image), PRF (profile) and EST (workstation). Search accepts the code typed in several ways (`Codigos.TentarLer`).
4. Every master-data table has the columns `ativo, criado_em, criado_por, atualizado_em, atualizado_por, desativado_em, desativado_por, versao_linha`. They are filled by trigger `tg_controle_linha`, not by the app.
5. **Who did it:** when opening each connection the app runs `set_config('econ.usuario_id', ...)` and `set_config('econ.estacao', ...)`. This is already in `BancoEconcenter.AbrirAsync`; always open connections through it.
6. **Optimistic locking:** every UPDATE from a screen has `WHERE id = @id AND versao_linha = @versao`. If 0 rows are affected, throw `ConflitoEdicaoException`, show "Este cadastro foi alterado em outro computador" and reload the screen.
7. Foreign keys always `ON DELETE RESTRICT`. Money is `numeric(12,2)` and dates are `timestamptz`.
8. **Schema changes** only through a new file `database/migrations/V00N__descricao.sql`. Never edit an applied migration. With each new migration, bump `BancoEconcenter.VersaoEsperada` and add `INSERT INTO versao_banco` at the end of the script. A new table gets the triggers automatically if the script repeats V001's `DO $$` trigger block, adapted to the new tables.
9. Seed data comes from `tools/gerar_v002.py`. To change seed data, create a new migration; do not alter V002.
10. Real time: triggers `tg_95_notificar` NOTIFY on channel `econ_mudancas`, and the screen listens with `EscutaMudancas` and reloads.

## Multiple computers and connection
- Each computer has `C:\ProgramData\Econcenter\config.ini`, with sections `[Servidor]` (Nome, Porta, Banco, Usuario, Senha, SSL), `[Estacao]` Nome, `[Arquivos]` Pasta and `[Tecnico]` SenhaHash.
- The password arrives as `texto:` at install. On first use the app encrypts it with DPAPI, rewrites it as `dpapi:` and never shows it.
- **Never show an IP** in the interface, only the computer name (SERVIDOR, RECEPCAO-01).
- Login shows only user and password. If the connection fails the message is "Não foi possível conectar ao servidor. Avise o administrador." The 5 test steps and codes (ERRO-CFG-01/02, ERRO-REDE-01, ERRO-BD-02..05) appear **only** under "▸ Mais informações".
- The administrator fixes the connection with the technical password (hash in `[Tecnico]`) or in Configurações → Conexão com o banco.
- **No logout for inactivity.** The user leaves by closing with Windows' X, and the session is closed in the database.
- The app's database user is `econcenter_app`, without DELETE or DDL permission. Only the Deployer uses the superuser.
- Files (images, PDFs) live in `\\SERVIDOR\Econcenter` and are mirrored to Google Drive by Drive for desktop. The database stores only the relative path.

## Users and permissions
- Profiles: Administrador (id 0, fixed, everything), Médica, Recepção, Auxiliar de laudo, and others the administrator creates.
- The 25 permission keys are in `Core/Dominio/Permissoes.cs` and table `permissoes`. Menu items and buttons without permission **disappear**; they are not disabled.
- Only the Administrator manages users (`cfg_users`). Passwords use PBKDF2 (`HashSenha`). After 5 errors the account is locked for 15 minutes.

## Screen rules (from the approved prototype)
- **Agenda:** 20-minute slots, but duration is only an **estimate** and never blocks; several people can be booked at the same time ("+ Marcar mais alguém às HH:MM").
  - "+ Urgência" button in red; the urgent card uses background #FFF1F0, border #E59A92 and the URGÊNCIA badge.
  - Works on weekends.
  - Pencil edits. Bin asks for confirmation inline, becomes status Cancelado and offers **Desfazer**.
  - "+ Outro exame (digitar)" creates an ad-hoc exam without prior registration.
  - The patient list is always visible; after saving, the form returns empty. A new patient gets an automatic record with PAC.
  - Private or insurance payment (card, authorisation code) and referring doctor.
- **Report (laudo):** the "Laudar hoje" queue is clickable and reorderable (‹ ›). A patient may have 3 or 4 exams, one per tab, in any order.
  - Each structure is Normal (standard text saved in the exam's record) or Alterado (free field).
  - A report can be marked "pronto" and later "reaberto". When all are ready, they go to the doctor to sign.
  - "Comparar com exames anteriores" opens a pop-up.
  - "Em edição" lock between computers.
- **Report printing:** A4. Page 1 has the text with the clinic header (logo, name, address, professional, registration, colour). Page 2 has 1 to 8 images resized and centred.
- **Settings:** tabs Clínica e profissional (logo upload and report preview), Aparência (menu colour, also used on the report), Horário (Outlook-like weekly grid), Exceções, Assinatura (admin), Nota fiscal (admin), Conexão com o banco (admin) and Imagens.
- **Generic brand:** until the clinic configures it, show "Nome da Clínica" and a dashed "LOGO" square. Never hard-code "Econcenter" in the interface.
- **No videos.** The option exists but ships turned off.
- **Accessibility and usability:** the receptionist is not technical. Use short Portuguese texts, 44 px targets, Inter/Segoe font, error messages that say what to do and confirmation before sensitive actions, always with Desfazer when possible.

## Tax and insurers
- NFS-e: Caicó (IBGE 2402006) uses the national standard. Service 40205 (LC 116 item 4.02). Issued through a third-party API: Focus NFe, NFE.io or PlugNotas.
- TUSS: 40901122 total abdomen, 40901114 breasts and 40901300 transvaginal. The others stay empty until confirmed with the insurer.
- TISS guides of type SP/SADT, grouped in batches per insurer and period, with denial (glosa) control.

## Report signature
- CFM (Res. 2.299/2021) requires an ICP-Brasil certificate for digital medical documents. Recommended: cloud certificate (VIDaaS or BirdID).
- The gov.br signature is "advanced" and only has a manual flow, because its API is not open to private systems.
- Signing is optional; a printed report with a handwritten signature remains valid.

## Working in this repository
- Build and test: `dotnet build Econcenter.sln` and `dotnet test`. Rule tests live in `tests/Econcenter.Testes`.
- To test the database from scratch, run the Deployer against a local PostgreSQL: `dotnet run --project src/Econcenter.Implantador`.
- Every new screen: open the matching `.dc.html` in `docs/prototipo/`, reproduce layout and behaviour, check permissions and write the rule tests.
- For SQL and indexes, consult the `supabase-postgres-best-practices` skill, but **ignore** the RLS and Supabase-specific parts. This project controls access through the app and the `econcenter_app` role.
- For Blazor screens, use `author-component`, `collect-user-input` and `coordinate-components`. Ignore the parts about server or WebAssembly render modes: this is Blazor Hybrid, everything runs in the app process.