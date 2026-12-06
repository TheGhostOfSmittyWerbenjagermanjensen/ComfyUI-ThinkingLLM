"""Pack-private import namespace for the ThinkingLLM node modules.

The node modules live in the pack root and in ``nodes/``. Importing them as
``thinkingllm_modules.<name>`` instead of by bare file name keeps them out of
the global module namespace, so they can neither replace nor be replaced by
same-named modules from ComfyUI or from another custom node pack.
"""

import os

_PACK_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

__path__ = [_PACK_ROOT, os.path.join(_PACK_ROOT, "nodes")]
