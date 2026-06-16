# from __future__ import annotations

# import threadinguuid
# import 
# from dataclasses import asdict

# from django.core.cache import cache

# from .services import extract_pdf

# TASK_TTL = 60 * 60  # 1 hour


# def _cache_key(task_id: str) -> str:
#     return f"batch_task:{task_id}"


# def start_batch_task(files: list[tuple[str, bytes]]) -> str:
#     task_id = str(uuid.uuid4())
#     state = {
#         "status": "processing",
#         "total": len(files),
#         "completed": 0,
#         "results": [],
#     }
#     cache.set(_cache_key(task_id), state, TASK_TTL)

#     thread = threading.Thread(target=_run_batch, args=(task_id, files), daemon=True)
#     thread.start()
#     return task_id


# def _run_batch(task_id: str, files: list[tuple[str, bytes]]) -> None:
#     key = _cache_key(task_id)
#     state = cache.get(key)

#     for filename, raw_bytes in files:
#         try:
#             result = extract_pdf(raw_bytes, filename=filename)
#             state["results"].append(
#                 {"filename": filename, "success": True, "data": asdict(result)}
#             )
#         except Exception as exc:
#             state["results"].append(
#                 {"filename": filename, "success": False, "errors": str(exc)}
#             )

#         state["completed"] += 1
#         cache.set(key, state, TASK_TTL)

#     state["status"] = "done"
#     cache.set(key, state, TASK_TTL)


# def get_task_state(task_id: str) -> dict | None:
#     return cache.get(_cache_key(task_id))
