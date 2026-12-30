# Code style: conventional Python (benchmark baseline)

This is the common industry default, used as the **reference point** against which FCIS is measured.

- Follow PEP 8. Use type hints everywhere. The code must pass `mypy --strict` and `ruff check`.
- Organize the code in layers: domain classes (entities with methods; mutable state is fine), a service layer, repositories.
- Use classes and inheritance when they fit the problem. Dataclasses are fine, frozen or not.
- Raise exceptions for errors and translate them at the boundary.
- Keep functions reasonably small and give things clear names.
- Write tests with pytest.
