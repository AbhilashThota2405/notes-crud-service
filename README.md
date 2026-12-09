# Notes CRUD Service

Simple in-memory notes CRUD used to demo an agent harness on an existing project.

## Git layout

| Branch | Status |
| --- | --- |
| `main` | Skeleton only. Left untouched. |
| `feature/create-note` | Feature 1 done |
| `feature/list-notes` | Features 1-2 done |
| `feature/update-note` | Features 1-3 done |
| Delete note | Not started. Use this for the harness demo. |

## Run tests

```powershell
python -m unittest -v
```

## Latest completed work

```powershell
git checkout feature/update-note
python -m unittest -v
```
