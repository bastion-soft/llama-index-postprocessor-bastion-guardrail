"""Bastion Prompt Protection — LlamaIndex integration (re-exports).

The implementation lives in the ``bastion-prompt-protection`` package
(``bastion_prompt_protection.integrations.llamaindex``). This module is a thin
LlamaIndex-namespace shim, published independently to PyPI and installable as
``llama-index-postprocessor-bastion-guardrail``.

Surfaces:

- :class:`BastionGuardQueryEngine` — wraps a query engine and blocks prompt
  injection *before* retrieval (the primary, pre-retrieval guardrail).
- :class:`BastionNodePostprocessor` — screens retrieved nodes for *indirect*
  injection smuggled into the RAG corpus.
- :class:`BastionWorkflowMixin` — a ``@step`` guard for ``Workflow``-based apps.
"""

from bastion_prompt_protection.integrations.llamaindex import (
    BastionGuardQueryEngine,
    BastionNodePostprocessor,
    BastionWorkflowMixin,
    PromptInjectionError,
    SafePassEvent,
)

__all__ = [
    "BastionNodePostprocessor",
    "BastionGuardQueryEngine",
    "BastionWorkflowMixin",
    "SafePassEvent",
    "PromptInjectionError",
]
