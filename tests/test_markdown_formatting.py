"""Exercise the browser's Markdown converter with a small DOM in Node.js."""

import shutil
import subprocess

import pytest

from agent_helper.browse_gateway import MARKDOWN_JS


def test_inline_markup_preserves_surrounding_whitespace():
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js is needed to execute the browser JavaScript")
    harness = r"""
const text = (s) => ({nodeType: 3, textContent: s});
const el = (tag, children, href = "") => ({
  nodeType: 1, tagName: tag, childNodes: children, href, hidden: false,
  getAttribute: () => null,
});
global.window = {getComputedStyle: () => ({display: "block", visibility: "visible"})};
global.document = {body: el("BODY", [el("P", [
  text("Hello"), el("STRONG", [text(" bold ")]), text("world"),
  el("EM", [text(" italic ")]), text("and"),
  el("A", [text(" link ")], "https://example.org/"), text("end"),
  el("B", [text(" ")]), text("next"),
])])};
const result = (CONVERTER)(10000);
if (result !== "Hello **bold** world *italic* and [link](https://example.org/) end next") {
  throw new Error(JSON.stringify(result));
}
""".replace("CONVERTER", MARKDOWN_JS)
    # Only the checked-in converter and the static DOM above are executed.
    subprocess.run([node, "-e", harness], check=True)  # noqa: S603
