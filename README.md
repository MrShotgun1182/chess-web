# Chess Web

Django 5.2, PostgreSQL and server-rendered templates with Tailwind CSS 4.
The [Persian homepage](http://127.0.0.1:8000/) presents live classes, recorded courses, instructor information and the shop. Schedule, lesson and product actions show availability notices until content is published.

## Run locally

Install Docker with Compose v2. From the repository root in PowerShell, create the local environment file once and start the development services.

```powershell
Copy-Item .env.example .env
docker compose up --build
```

On Linux or macOS use `cp .env.example .env`. The example values are for local development only.
Set WEB_PORT in .env if port 8000 is occupied. Compose waits for PostgreSQL, runs migrations and starts Django.
Open [health](http://127.0.0.1:8000/health/) to check for `{"status":"ok"}`. This checks the process only.
To access [admin](http://127.0.0.1:8000/admin/), run `docker compose exec web python manage.py createsuperuser`.

## Verify

With the services running, use another terminal.

```sh
docker compose exec web python manage.py check
docker compose exec web python manage.py makemigrations --check --dry-run
docker compose exec web python manage.py test
docker compose exec web python manage.py findstatic css/output.css
```

Run `docker compose down` to stop the stack and retain the database volume.
Python, template and static/landing edits are mounted during development. Rebuild with `docker compose up --build` after changing dependencies, CSS or template utility classes.
To build CSS on the host with Node.js 24, run `npm --prefix frontend ci` and `npm --prefix frontend run build`. The generated file is ignored by Git.

## Architecture and workflow

- [Architecture guide v3](documents/django-architecture-guide-v3.md) defines naming, public package exports and layer boundaries. Place new feature apps under `apps/` and register them by direct package name.
- [Requirements](documents/srs.md) tracks confirmed scope. [OpenSpec](openspec/specs/) holds accepted scenarios. Validate with `npx --yes @fission-ai/openspec@2.3.0 validate --all --strict`.
- [Codex instructions](AGENTS.md) reference the project skills in `.agents/skills/`. Project configuration lives in `.codex/config.toml`.

The architecture guide and development tooling are adapted from [coffee-web](https://github.com/MrShotgun1182/coffee-web/tree/fc69bfdecbe93c07b48fcf067a2e5d86fdd8a9a2).
