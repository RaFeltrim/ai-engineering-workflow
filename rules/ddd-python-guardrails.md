---
trigger: glob
globs: "**/*.py"
description: Python DDD, Repository/UnitOfWork, CQRS, and Fake-first testing guardrails
---

- **Domain Purity (`domain.py` / `model.py`):** Keep domain models pure Python (POPOs/entities/value objects) with zero imports from ORMs (SQLAlchemy/Django), web frameworks (FastAPI/Flask), HTTP clients, or filesystem/env config.
- **Aggregate Event Tracking (`seen`):** Concrete repositories (e.g., `SqlAlchemyRepository`) must register fetched and added aggregates in `self.seen` so `UnitOfWork.collect_new_events()` captures `aggregate.events` on `commit()`.
- **No Circular Imports in Message Bus:** Keep `messages.py` (`commands.py` / `events.py`) dependency-free from `handlers.py` and `messagebus.py`.
- **CQRS Separation:** Route read/GET queries through lightweight read projections (`read_model.py` / `views.py`) instead of hydrating write aggregates or mixing raw SQL into command handlers.
- **Test with Fakes:** Write unit and service-layer tests against explicit in-memory `FakeRepository` and `FakeUnitOfWork` implementations of your abstract ports rather than over-mocking ORM sessions with `MagicMock`.
