"""Python-Markdown extension for tianshu.io.

Usage (`mkdocs.yml`; works with both MkDocs and Zensical):

    markdown_extensions:
      - site_ext:
          data: data
          templates: templates
          people: data/people.yaml
          me: Tianshu Huang

Syntax:

- `::: name` on its own line renders `templates/name.md` with
  `data/name.yaml` as the Jinja context.
- `::: data@template` renders `templates/template.md` with
  `data/data.yaml`.
- `[Name][?]` links `Name` to their page in `people`; `me` is bolded
  instead, and unknown names are left as plain text. An optional marker may
  follow a colon, e.g. `[Name:*][?]` for equal contribution.

Data files are re-read on every page so that `serve` picks up edits.
"""

import logging
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import yaml
from jinja2 import Environment, FileSystemLoader
from markdown import Extension, Markdown
from markdown.preprocessors import Preprocessor

__all__ = ["SiteExtension", "makeExtension"]

log = logging.getLogger(__name__)

# Preprocessor priorities. Both must run before Python-Markdown's raw HTML
# block stasher (20) since templates emit HTML; templates run first so that
# their output can contain collaborator links.
_PRIORITY_TEMPLATES = 29
_PRIORITY_PEOPLE = 28


def _photos(data: dict[str, Any]) -> dict[str, Any]:
    """Resolve photo ids and camera body / lens names."""
    equipment = data["equipment"]
    for photos in data["photos"].values():
        for photo in photos:
            photo["id"] = Path(photo["path"]).stem

            lens = photo.get("lens", "")
            if "+" in lens:
                lens, body = lens.split("+", 1)
            else:
                body = equipment["default_cameras"].get(lens)

            photo["body"] = equipment["cameras"].get(body, "Unknown")
            photo["lens"] = equipment["lenses"].get(lens, "Unknown")
            if photo["body"] == "Unknown":
                log.warning(f"Unknown body for photo {photo['path']}: {body}")
            if photo["lens"] == "Unknown":
                log.warning(f"Unknown lens for photo {photo['path']}: {lens}")

            if "desc" in photo:
                photo["desc"] = photo["desc"].replace('"', "&quot;")
    return data


#: Per-dataset hooks applied to the loaded YAML before rendering.
CONTEXT_HOOKS: dict[str, Callable[[dict[str, Any]], dict[str, Any]]] = {
    "photos": _photos,
}


class TemplatePreprocessor(Preprocessor):
    """Expand `::: name` and `::: data@template` directives."""

    pattern = re.compile(
        r"^::: (?:(?P<data>\w+)@)?(?P<template>\w+)[ \t]*$", re.MULTILINE)

    def __init__(self, md: Markdown, data: Path, templates: Path) -> None:
        super().__init__(md)
        self.data = data
        self.env = Environment(loader=FileSystemLoader(templates))

    def render(self, match: re.Match[str]) -> str:
        template = match.group("template")
        name = match.group("data") or template
        with open(self.data / f"{name}.yaml") as f:
            context = yaml.safe_load(f)
        if name in CONTEXT_HOOKS:
            context = CONTEXT_HOOKS[name](context)
        # Reload the template each time so edits are picked up by `serve`.
        self.env.cache = None
        return self.env.get_template(f"{template}.md").render(**context)

    def run(self, lines: list[str]) -> list[str]:
        text = "\n".join(lines)
        if "::: " not in text:
            return lines
        return self.pattern.sub(self.render, text).split("\n")


class PeoplePreprocessor(Preprocessor):
    """Expand `[Name][?]` collaborator links."""

    pattern = re.compile(r"\[([^\[\]]*?)\]\[\?\]")

    def __init__(self, md: Markdown, people: Path, me: str) -> None:
        super().__init__(md)
        self.people = people
        self.me = me

    def run(self, lines: list[str]) -> list[str]:
        text = "\n".join(lines)
        if "][?]" not in text:
            return lines

        with open(self.people) as f:
            people: dict[str, str] = yaml.safe_load(f)["people"]

        def replace(match: re.Match[str]) -> str:
            name, _, marker = match.group(1).partition(":")
            # Escape '*' so adjacent markers aren't parsed as emphasis.
            suffix = marker.replace("*", "&ast;")
            if name == self.me:
                return f"**{name}**{suffix}"
            if name in people:
                return f"[{name}]({people[name]}){suffix}"
            return f"{name}{suffix}"

        return self.pattern.sub(replace, text).split("\n")


class SiteExtension(Extension):
    """Site-specific Markdown extension; see module docstring."""

    def __init__(self, **kwargs: Any) -> None:
        self.config = {
            "data": ["data", "Directory containing YAML data files."],
            "templates": ["templates", "Directory containing templates."],
            "people": ["data/people.yaml", "Collaborator index."],
            "me": ["Tianshu Huang", "Name to bold instead of linking."],
        }
        super().__init__(**kwargs)

    def extendMarkdown(self, md: Markdown) -> None:
        cfg = self.getConfigs()
        md.preprocessors.register(
            TemplatePreprocessor(
                md, Path(cfg["data"]), Path(cfg["templates"])),
            "site_ext_templates", _PRIORITY_TEMPLATES)
        md.preprocessors.register(
            PeoplePreprocessor(md, Path(cfg["people"]), cfg["me"]),
            "site_ext_people", _PRIORITY_PEOPLE)


def makeExtension(**kwargs: Any) -> SiteExtension:
    return SiteExtension(**kwargs)
