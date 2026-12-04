# 1. Incident: Stale CBSE Answer After Document Update

**Summary:** The CBSE Knowledge Assistant returns an outdated answer from its semantic cache even after the corresponding source document has been updated.

## 2. Symptoms

- Users receive answers based on an older version of a recently updated CBSE document.
- The same outdated answer is repeatedly returned.
- The document update reports successful tombstoning and ingestion.
- Response metadata indicates a semantic cache hit.
- Multiple users report the same outdated information.

## 3. Likely Root Cause

The likely cause is that the assistant is reading an old entry from the SQLite semantic cache (`results.db`, table `query_cache`). A sufficiently similar question (similarity threshold 0.95) can return a stored answer without fresh retrieval. The update pipeline already clears the cache by default, so investigate whether the update and assistant processes are using different `results.db` files. The cache functions use a relative database path, which can resolve to different files when the processes run from different working directories. Also check whether an alternate update path skipped cache clearing.

## 4. Diagnostic Steps

Run commands from the `Week10` directory. Confirm this is the same working directory used by the assistant process.

**1. Identify the database file and inspect cache statistics and matching questions.**

```powershell
@'
import os
import sqlite3
from pathlib import Path
from src.rag import cache

db = Path("./results.db").resolve()
print("Working directory:", os.getcwd())
print("Cache database:", db)
print("Database exists:", db.exists())

if db.exists():
    print("Cache statistics:", cache.stats(str(db)))
    conn = sqlite3.connect(str(db))
    rows = conn.execute("""
        SELECT question, answer, hit_count, created_ts
        FROM query_cache
        WHERE question LIKE '%CBSE%'
        ORDER BY created_ts DESC
        LIMIT 10
    """).fetchall()
    for row in rows:
        print(row)
    conn.close()
'@ | python -
```

Expected: The database path and cache statistics are displayed. Inspect matching questions and answers for an entry containing the outdated response. Compare its creation time with the document-update time.

**2. Inspect live retrieval independently of the semantic cache.**

```powershell
@'
from src.rag.retrieval import retrieve

question = "What is the CBSE scheme of studies for Class IX for 2026-27?"
for item in retrieve(question, k=3):
    doc = item["doc"]
    print("Source:", doc.get("source"))
    print("Deleted at:", doc.get("deleted_at"))
    print("Text:", doc.get("text", "")[:500])
'@ | python -
```

Expected: Relevant chunks from the updated document, with `Deleted at: None`. Tombstoned or missing updated content indicates a separate retrieval issue.

**3. Confirm whether the assistant is returning a cached answer.**

```powershell
@'
from src.rag.qdrant_rag import ask_rag

question = "What is the CBSE scheme of studies for Class IX for 2026-27?"
result = ask_rag(question)
print("Cache hit:", result.get("cache_hit"))
print("Matched question:", result.get("matched"))
print("Similarity:", result.get("similarity"))
print("Answer:", result.get("answer"))
'@ | python -
```

Expected: `cache_hit: True`, similarity at or above `0.95`, and the affected answer. If it is a cache miss, this command may generate and store a new answer; interpret the result accordingly.

## 5. Fix

**1. Clear the cache database used by the assistant.**

Run this from the assistant's actual working directory. Use the absolute database path confirmed during diagnosis.

```powershell
@'
from pathlib import Path
from src.rag import cache

db = str(Path("./results.db").resolve())
print("Clearing:", db)
print("Entries cleared:", cache.clear(db))
'@ | python -
```

Expected: The number of deleted cache entries is displayed. This clears semantic-cache entries, not the Qdrant knowledge base.

**2. Confirm the cache is empty.**

```powershell
@'
from pathlib import Path
from src.rag import cache

db = str(Path("./results.db").resolve())
print(cache.stats(db))
'@ | python -
```

Expected: `n_entries` is `0` and `total_hits` is `0`.

**3. Ask the original question again.**

```powershell
@'
from src.rag.qdrant_rag import ask_rag

question = "What is the CBSE scheme of studies for Class IX for 2026-27?"
result = ask_rag(question)
print("Cache hit:", result.get("cache_hit"))
print("Answer:", result.get("answer"))
'@ | python -
```

Expected: `cache_hit: False` and an answer based on the updated CBSE content. The answer is stored in the cache.

## 6. Verification

1. Confirm the first question after clearing the cache returns `cache_hit: False` and reflects the updated document.
2. Ask the same question again and confirm `cache_hit: True` with the same refreshed answer.
3. Run `cache.stats()` and confirm the refreshed entry exists.

## 7. Post-Incident Actions

1. Add a regression test to ensure document updates continue clearing the semantic cache by default.
2. Standardise the cache database path so the update pipeline and assistant always use the same database.
3. Notify the six affected users, explain the correction, and ask them to recheck the answer.
4. Introduce cache-hit-rate monitoring. Investigate sustained rates above 90% over one hour as a monitoring signal, not as proof of a cache incident.

## 8. Time Budget

| Activity | Estimated time |
|---|---:|
| Diagnosis | 8 minutes |
| Fix and cache verification | 3 minutes |
| Post-incident actions and communication | 15 minutes |
| **Total** | **Approximately 25 minutes** |