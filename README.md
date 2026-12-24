# Learn Pydantic 2026

A sequence of nine Python scripts where I practiced Pydantic v2 schemas, data validation, custom validators, nested models, and serialization.

<p align="center">
  <img src="https://img.shields.io/badge/level-foundation-orange" alt="Level: Foundation" />
  <img src="https://img.shields.io/badge/Python-3.12-blue" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Pydantic-2.14.4-E92063" alt="Pydantic 2.14.4" />
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License" />
</p>

<table>
  <thead>
    <tr>
      <th colspan="2">Link Matrix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>GitHub</td>
      <td><a href="https://github.com/Sonu0Sharma/Learn_Pydantic_2026">https://github.com/Sonu0Sharma/Learn_Pydantic_2026</a></td>
    </tr>
    <tr>
      <td>Blog (Part 1)</td>
      <td><a href="https://medium.com/@sonusharmaofficial01mail/pydantic-the-origin-roots-02148e49e025">https://medium.com/@sonusharmaofficial01mail/pydantic-the-origin-roots-02148e49e025</a></td>
    </tr>
    <tr>
      <td>Blog (Part 2)</td>
      <td><a href="https://medium.com/@sonusharmaofficial01mail/pydantic-foundation-basemodel-validators-nested-models-serialization-part-2-0e6075737d67">https://medium.com/@sonusharmaofficial01mail/pydantic-foundation-basemodel-validators-nested-models-serialization-part-2-0e6075737d67</a></td>
    </tr>
  </tbody>
</table>

> **Context:** This repository documents my hands-on exploration of Pydantic v2 while learning FastAPI. The focus is on building familiarity through practice — the code here reflects a learning process, not a finished product.

---

## What This Covers

- **Motivation (`L1`)**: Contrasting untyped functions, Python type hints, and manual conditional checks to identify scalability issues in both type and value validation.
- **Type Validation (`L2`)**: Defining a `BaseModel` schema (`Patient`), unpacking dictionary inputs into instances, and passing validated objects to database-style functions.
- **Optional Fields & Defaults (`L3`)**: Mixing required fields with `Optional`, `List`, and `Dict` fields using default values alongside automatic type coercion (e.g., `'32'` → `32`).
- **Data Validation & Metadata (`L4`)**: Validating custom formats (`EmailStr`, `AnyUrl`), enforcing bounds with `Field` (`ge`, `lt`, `gt`, `max_length`, `strict=True`), attaching API-ready metadata via `Annotated`, and observing default-value validation behavior.
- **Field Validators (`L5`)**: Writing `@field_validator` class methods for custom rules (allowed email domains), field transformations (uppercasing names), and comparing `mode='before'` vs. `mode='after'`.
- **Model Validators (`L6`)**: Implementing cross-field checks with `@model_validator(mode='after')` so patients aged `60` or above must include an emergency contact.
- **Computed Fields (`L7`)**: Adding derived attributes using `@computed_field(return_type=float)` with `@property` to calculate `bmi` from `weight` and `height`.
- **Nested Models & Serialization (`L8`–`L9`)**: Composing an `Address` model inside `Patient`, contrasting `**data`, `model_validate()`, and `model_validate_json()`, and exporting models with `model_dump()` / `model_dump_json()` (`include`, `exclude`, `exclude_unset`).

### Key Decorators & Methods Practiced

- `BaseModel`, `Field`, `EmailStr`, and `AnyUrl` for typed schema definitions and constraints.
- `@field_validator` (with `mode='before'` and default `mode='after'`) for single-field rules and transforms.
- `@model_validator(mode='after')` for cross-field validation across the full model instance.
- `@computed_field` combined with `@property` for derived read-only attributes.
- `model_validate()`, `model_validate_json()`, `model_dump()`, and `model_dump_json()` for deserialization and serialization.

---

## Repository Structure

```text
.
├── assets/                          # Diagrams and visuals from the Medium series
├── L1_why_pydantic.py               # Manual checks vs. scalable validation
├── L2_pydantic_type_validation.py   # Basic BaseModel and dict unpacking
├── L3_pydantic_optional_feilds.py   # Optional fields, defaults, coercion
├── L4_pydantic_data_validation.py   # EmailStr, AnyUrl, Field, Annotated
├── L5_pydantic_feild_validator.py   # @field_validator and before/after modes
├── L6_pydantic_model_validator.py   # Cross-field @model_validator rules
├── L7_pydantic_computed_feild.py    # Derived @computed_field with @property
├── L8_pydantic_nested_models.py     # Nested Address/Patient composition
├── L9_pydantic_serialization.py     # model_dump() / model_dump_json() options
├── .python-version                  # Pinned Python 3.12 version
├── pyproject.toml                   # Package metadata and dependencies
├── uv.lock                          # Locked dependency graph
├── .gitignore                       # Ignores .venv/, caches, and .env
├── LICENSE                          # MIT License
└── README.md
```

Note: `.venv/` and `__pycache__/` are created locally and are gitignored.

## Technologies

- **Language:** Python `3.12` (`3.12.4`)
- **Validation:** `pydantic[email]` `2.14.4` (pulls in `email-validator` `2.4.0` for `EmailStr`)
- **Tooling:** `uv` `0.13.9` for virtual environment and dependency management

## Getting Started

```bash
git clone https://github.com/Sonu0Sharma/Learn_Pydantic_2026.git
cd Learn_Pydantic_2026
uv sync
uv run python L2_pydantic_type_validation.py
```

Replace the script name to run any lesson from `L1` through `L9`. Note that `L1_why_pydantic.py` intentionally raises a `TypeError` to demonstrate manual conditional checks failing on invalid input.

## Reflections

Working through these nine scripts using a single `Patient` domain made it clear how Pydantic replaces repetitive `if type(...)` guards with declarative schemas, field-level rules, and cross-field validators. The subtler behaviors — such as default values skipping validation, `mode='before'` receiving raw pre-coercion input, and `exclude_unset` during serialization — stood out as details that matter when wiring models into FastAPI endpoints. Next, I plan to apply these patterns directly in request/response schemas and write follow-up notes covering each lesson.

## License

This repository is licensed under the [MIT License](./LICENSE).
