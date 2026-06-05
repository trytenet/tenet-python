# Publishing tenet-sdk (PyPI) + the public repo

**Status:** package verified building + installing clean (2026-06-04, sandbox). Wheel: `tenet_sdk-0.1.0`.
**One-time setup is ~10 minutes; each release after that is one command.**

## 1. One-time: PyPI account (Marcus)
1. Create an account at https://pypi.org/account/register/ (use team@trytenet.com once forwarding works, else your Gmail; enable 2FA — required).
2. Account settings → API tokens → "Add API token" → scope "Entire account" for the FIRST upload (you can re-scope to the project after it exists). Copy the `pypi-...` token.

## 2. First publish (claims the name — do this ASAP)
```bash
cd packages/sdk-python
rm -rf dist && python3 -m pip install build twine
python3 -m build                       # builds sdist + wheel into dist/
python3 -m twine upload dist/*         # username: __token__   password: pypi-<token>
```
Then prove it like a stranger (this is V3 step B0):
```bash
cd /tmp && python3 -m venv fresh && ./fresh/bin/pip install tenet-sdk
./fresh/bin/python -c "from tenet import TenetClient; print('ok')"
```

## 3. Public repo (`trytenet/tenet-python`)
The SDK ships from the monorepo, but the public repo is what PyPI links to and
what developers (and the LangChain directory) inspect.
```bash
bash scripts/release/export-public-sdk.sh   # exports a clean copy to ~/Desktop/tenet-python
cd ~/Desktop/tenet-python
git init && git add -A && git commit -m "tenet-sdk 0.1.0"
# create the PUBLIC repo trytenet/tenet-python on GitHub (no README/license — we have them), then:
git remote add origin https://github.com/trytenet/tenet-python.git
git branch -M main && git push -u origin main
```
Fresh history by design: the monorepo's history (and anything ever pasted in it) never leaks.

## 4. Releases after that
Bump `version` in pyproject.toml → `python3 -m build && python3 -m twine upload dist/*` → re-run the export script → commit+push the public repo. (A GitHub Action with trusted publishing can replace this later; manual is fine at this stage.)

## 5. npm (defensive, 5 min)
Even though we're Python-first: create the npm account/org and claim the name so nobody squats it. `npm login` → publish a minimal placeholder under `tenet` (or reserve the `@tenet` org name). Real TS SDK publish is a later decision.
