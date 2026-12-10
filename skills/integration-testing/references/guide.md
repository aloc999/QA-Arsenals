# Integration Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. They illustrate PostgreSQL with Docker Compose, JavaScript `node:test`, and the `pg` client; use the repository's existing images, migration tool, runner, and database library.

## Boundary design checklist

- [ ] Name the real caller, real collaborator, and protocol being verified.
- [ ] Mark caches, message brokers, third parties, and browsers as real, virtualized, or outside scope.
- [ ] Select one observable outcome at each side of the boundary.
- [ ] Reuse production configuration and migration code paths with test-safe values.
- [ ] Allocate a run-scoped database, schema, topic, and credentials.
- [ ] Define readiness, migration, seed, teardown, log capture, and resource limits.
- [ ] Record which errors indicate a blocked environment versus a failed behavior.

## Adaptable disposable dependency

```yaml
# compose.integration.yaml
services:
  postgres:
    image: "postgres:${QA_POSTGRES_VERSION:?set QA_POSTGRES_VERSION}"
    environment:
      POSTGRES_USER: qa
      POSTGRES_PASSWORD: qa-local-only
      POSTGRES_DB: qa_integration
    ports:
      - "127.0.0.1:${QA_POSTGRES_PORT:-55432}:5432"
    tmpfs:
      - /var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U qa -d qa_integration"]
      interval: 1s
      timeout: 2s
      retries: 30
```

Choose `QA_POSTGRES_VERSION` from the version supported by the application. `tmpfs` gives this dedicated instance an ephemeral data directory; the Compose project name isolates its containers and network.

```bash
# Proposed lifecycle commands; use a unique project name and preserve exit codes.
export QA_POSTGRES_VERSION='<application-supported-version>'
export QA_DATABASE_URL='postgresql://qa:qa-local-only@127.0.0.1:55432/qa_integration'
COMPOSE_PROJECT_NAME="qa-int-${USER}-$$" docker compose -f compose.integration.yaml up -d --wait
COMPOSE_PROJECT_NAME="qa-int-${USER}-$$" docker compose -f compose.integration.yaml logs postgres > artifacts/postgres.log
COMPOSE_PROJECT_NAME="qa-int-${USER}-$$" docker compose -f compose.integration.yaml down -v
```

In automation, keep one exported project-name variable and run `down -v` in a trap/finally path. The logs command above captures current content but does not itself prove health or test execution.

## Adaptable schema fixture

```sql
-- schema.integration.sql — replace with the repository's real migrations when available.
CREATE TABLE widgets (
  id BIGSERIAL PRIMARY KEY,
  external_id TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL CHECK (length(name) BETWEEN 1 AND 80),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

A real integration suite should normally run existing migrations rather than maintain a second schema. This small fixture is useful when the test explicitly targets only this repository contract.

## Adaptable repository interaction test

```js
// widget-repository.integration.test.js
import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { after, before, beforeEach, test } from 'node:test';
import pg from 'pg';

const pool = new pg.Pool({ connectionString: process.env.QA_DATABASE_URL, max: 2 });

before(async () => {
  const schema = await readFile(new URL('./schema.integration.sql', import.meta.url), 'utf8');
  await pool.query(schema);
});

beforeEach(async () => {
  await pool.query('TRUNCATE widgets RESTART IDENTITY');
});

after(async () => {
  await pool.end();
});

test('unique external IDs reject duplicate inserts and preserve the first row', async () => {
  const id = `qa-${randomUUID()}`;
  const first = await pool.query(
    'INSERT INTO widgets(external_id, name) VALUES ($1, $2) RETURNING id, external_id, name',
    [id, 'first'],
  );

  await assert.rejects(
    pool.query('INSERT INTO widgets(external_id, name) VALUES ($1, $2)', [id, 'duplicate']),
    (error) => error.code === '23505',
  );
  const rows = await pool.query('SELECT external_id, name FROM widgets');
  assert.equal(rows.rowCount, 1);
  assert.deepEqual(rows.rows[0], { external_id: first.rows[0].external_id, name: 'first' });
});
```

Run this file serially because it truncates its dedicated table. For parallel suites, allocate one schema or database per worker and apply migrations within that namespace.

## High-value integration cases

- Migration up/down or forward-only policy against an empty and an upgraded database.
- Parameter binding, null handling, unique/check/foreign-key constraints, and transaction rollback.
- Connection timeout, authentication failure, pool exhaustion, and clean client shutdown.
- Message publish/consume with schema validation, duplicate delivery, and dead-letter behavior.
- Cache miss/hit, serialization compatibility, expiration, and stale-value handling.
- HTTP middleware order for authentication, correlation IDs, errors, and response encoding.

## Evidence and teardown checklist

- [ ] Capture image/client versions, migration revision, compose project, test command, and exit status.
- [ ] Separate dependency-startup blocked, migration failed, test assertion failed, and cleanup failed.
- [ ] Preserve relevant service logs without dumping secrets or unrelated tenant data.
- [ ] Confirm test data carries a run ID and only the current run's namespace is truncated.
- [ ] Repeat once from a newly created environment to validate the lifecycle itself.
- [ ] Report unrun related suites and resource constraints explicitly.
