"""Transactional FTS5 candidate selection. No result text ever comes from this database."""
from __future__ import annotations

from contextlib import closing
import json
import os
import time

from .markdown import Document
from .scope import digest, require


SCHEMA = 1
APP_ID = 0x4142434D


def initialize(db):
    app, = db.execute("PRAGMA application_id").fetchone()
    version, = db.execute("PRAGMA user_version").fetchone()
    if app == APP_ID and version == SCHEMA:
        return 0
    # Never adopt an unknown database, even in a designated runtime directory.
    require(app == APP_ID or (app == 0 and not db.execute("SELECT 1 FROM sqlite_master").fetchone()),
            "not a helper cache")
    db.execute("DROP TABLE IF EXISTS sections")
    db.execute("DROP TABLE IF EXISTS files")
    db.execute("CREATE TABLE files(scope TEXT, path TEXT, stamp TEXT, PRIMARY KEY(scope,path))")
    # Substring trigrams preserve punctuation-heavy literal matching. Short queries use live search.
    db.execute("CREATE VIRTUAL TABLE sections USING fts5(scope UNINDEXED, path UNINDEXED, "
               "context, body, tokenize='trigram')")
    db.execute(f"PRAGMA application_id={APP_ID}")
    db.execute(f"PRAGMA user_version={SCHEMA}")
    return 1


def refresh(db, scope, key, files):
    identity = [str(scope.workspace), scope.project, scope.ref, key, str(scope.roots[key])]
    token = digest(json.dumps(identity).encode())
    old = dict(db.execute("SELECT path, stamp FROM files WHERE scope=?", (token,)))
    for loc in old.keys() - files.keys():
        db.execute("DELETE FROM sections WHERE scope=? AND path=?", (token, loc))
        db.execute("DELETE FROM files WHERE scope=? AND path=?", (token, loc))
    for loc, stamp in files.items():
        value = json.dumps(stamp)
        if old.get(loc) == value:
            continue
        if loc in old:
            db.execute("DELETE FROM sections WHERE scope=? AND path=?", (token, loc))
        doc = Document(scope.read(loc))
        meta = doc.metadata()
        context = "\n".join((loc, meta.get("title", ""), meta.get("aliases", ""),
                             meta.get("description", ""))).casefold()
        db.executemany("INSERT INTO sections VALUES (?,?,?,?)",
                       ((token, loc, context, body.casefold()) for _, _, body in doc.sections()))
        db.execute("INSERT OR REPLACE INTO files VALUES(?,?,?)", (token, loc, value))
    return token


def candidates(directory, scope, keys, files, query, metrics):
    import sqlite3
    from .search import words

    terms = set(w for w in words(query) if len(w) >= 3)
    if not terms:
        return None
    expression = " AND ".join('"' + t + '"' for t in sorted(terms))
    path = directory / "search.sqlite3"
    try:
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600))
    except FileExistsError:
        pass
    with closing(sqlite3.connect(path, timeout=0.075)) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA temp_store=MEMORY")
        db.execute("BEGIN IMMEDIATE")
        metrics["rebuilds"] = initialize(db)
        tokens = [refresh(db, scope, key, {k: v for k, v in files.items() if k.startswith(key+"/")})
                  for key in keys]
        metrics["refresh_ms"] = round((time.monotonic() - metrics["start"]) * 1000, 2)
        hits = set()
        for token in tokens:
            rows = db.execute("SELECT DISTINCT path FROM sections WHERE sections MATCH ? AND scope=?",
                              (expression, token))
            hits.update(loc for loc, in rows if loc in files)
        db.commit()
        return hits
