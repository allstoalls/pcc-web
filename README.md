# pcc-web

The scalar API applies browser ASCII case conversion without changing non-ASCII characters. The renderer also uses the internal DOM, CSS and event implementations. This release implements a subset of browser behavior.

## Try it

Use Python 3.11 or later. Install the matching alpha release with
`python -m pip install pcc-web==0.1.0a0`.

```python
from pcc_web import jsBrowserAsciiLower

assert jsBrowserAsciiLower("ABC") == "abc"
```

## Workspace renderer

The [workspace profile](workspace/profile.json) supplies `pcc_web.runtime`
for the [Harness workspace](https://github.com/allstoalls/harness/tree/main/workspace).
It provides DOM state, event dispatch, CSS declarations and layout measurements.
The workspace and welcome renderer use separate import roots. Keep the sibling
checkouts together and run `python3.15 -I tools/run_workspace.py --verify`
from Harness to check the complete set of package hashes and ABI identifiers.

## Runtime and tests

The `pcc_web.runtime` subpackage contains Python modules for the
[Harness welcome renderer](https://github.com/allstoalls/harness). They share
an execution context provided by `pcc_js.runtime`. The package pins compatible
versions where needed. To isolate applications, create separate `Program()`
instances and pass an explicit context to libraries that should share state.

The wheel includes generated Python, metadata and third-party notices.
Installation and execution require no TypeScript compiler. Source paths in the
debug maps use a logical `/sources/` prefix. This release covers a subset of
the upstream APIs. Native PCC execution has separate qualification requirements.

After installing the wheel, run these checks from the repository root.

```sh
python -I tests/test_direct_semantics.py
python -I tests/test_linked_context.py
```

## Source and license

The repository includes TypeScript source under `semantics/` and the
generated Python library. The scalar entry points and dependencies are
listed in `translation/composition.json`. The translation toolchain is
maintained separately. Building a wheel uses the checked-in Python files.
Both the wheel and the Python source distribution exclude TypeScript.

The project's own code is available under the MIT license. Third-party
components retain their original terms. Their notices travel with the
runtime under `runtime/licenses/`.
