# WonderBuddy Mobile UI — Regression Test Report

## Result
**30 tests passed.** All Python files in the project passed bytecode compilation.

## Test breakdown
| Test area | Tests |
|---|---:|
| Learning loop integration | 4 |
| Repository integration | 2 |
| Application DTOs | 2 |
| Catalogue | 2 |
| Early learner prompt | 1 |
| Early learner quiz | 3 |
| Learning service | 2 |
| Mobile UI regression checks | 4 |
| Safety | 5 |
| Subject selection | 5 |
| **Total** | **30** |

## New mobile UI regression checks
- Main navigation is rendered in the page area and sidebar starts collapsed.
- Responsive CSS includes breakpoints for 768px and 380px.
- Touch controls have a minimum mobile height and tabs support horizontal overflow.
- Home provides a direct Explore & Learn action and subject selection handoff.
- Active `src/wonderbuddy/ui` files match the legacy root `ui/` mirror.

## Validation performed
- `python -m pytest -q`: 30 passed.
- Python syntax compilation: 78 Python files, no compilation errors.

## Not performed
- Streamlit runtime launch: Streamlit is not installed in the build environment.
- Real-device/browser visual testing: no iOS Safari or Android Chrome device session was available.
- Therefore, this report confirms automated regression and syntax checks, not pixel-perfect validation on physical phones.
