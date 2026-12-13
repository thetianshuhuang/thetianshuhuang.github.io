import logging
import os
import re
from typing import cast

import yaml
from jinja2 import Template
from mkdocs.config import Config
from mkdocs.config import config_options as opt
from mkdocs.config.defaults import MkDocsConfig
from mkdocs.plugins import BasePlugin
from mkdocs.structure.files import Files
from mkdocs.structure.pages import Page


class _TemplateConfig(Config):
    template = opt.File(exists=True, default='template.md')
    context = opt.File(exists=True, default='context.yaml')
    key = opt.Type(str)


class CollaboratorsConfig(Config):
    name = "Tianshu Huang"
    index = opt.Type(str, default='data/people.yaml')


class CollaboratorsPlugin(BasePlugin[CollaboratorsConfig]):

    def on_config(self, config: MkDocsConfig) -> MkDocsConfig:
        plugin_cfg = cast(
            CollaboratorsConfig,
            config.plugins['collaborators'].config)  # type: ignore
        with open(plugin_cfg.index) as f:
            self.collaborators = yaml.safe_load(f)["people"]

        return config

    def on_page_markdown(
        self, markdown: str, /, *, page: Page,
        config: MkDocsConfig, files: Files
    ) -> str:
        plugin_cfg = cast(
            CollaboratorsConfig,
            config.plugins['collaborators'].config)  # type: ignore

        def replace_pattern(match: re.Match[str]) -> str:
            name, _, marker = match.group(1).partition(":")
            # Escape '*' so adjacent markers aren't parsed as emphasis.
            suffix = marker.replace('*', '&ast;')
            if name == plugin_cfg.name:
                return f"**{name}**{suffix}"
            elif name in self.collaborators:
                url = self.collaborators[name]
                return f"[{name}]({url}){suffix}"
            else:
                return f"{name}{suffix}"

        pattern = re.compile(r"\[([^\[\]]*?)\]\[\?\]")
        return pattern.sub(replace_pattern, markdown)


class PhotosConfig(Config):
    index = opt.Type(str, default='data/photos.yaml')


class PhotosPlugin(BasePlugin[PhotosConfig]):

    def on_config(self, config: MkDocsConfig) -> MkDocsConfig:
        plugin_cfg = cast(
            PhotosConfig,
            config.plugins['photos'].config)  # type: ignore

        return config

    def on_page_markdown(
        self, markdown: str, /, *, page: Page,
        config: MkDocsConfig, files: Files
    ) -> str:
        if "::: photos" not in markdown:
            return markdown

        with open(os.path.join(os.path.dirname(__file__), 'photos.html')) as f:
            template = Template(f.read())

        plugin_cfg = cast(
            PhotosConfig,
            config.plugins['photos'].config)  # type: ignore

        with open(plugin_cfg.index) as f:
            data = yaml.safe_load(f)

        for section, photos in data["photos"].items():
            for photo in photos:
                photo['id'] = photo["path"].split('/')[-1].split('.')[0]

                lens = photo.get('lens')
                if '+' in lens:
                    lens, body = lens.split('+')
                else:
                    body = data['equipment']["default_cameras"].get(lens)

                photo['body'] = data['equipment']['cameras'].get(body, 'Unknown')
                photo['lens'] = data['equipment']['lenses'].get(lens, 'Unknown')

                if photo['body'] == "Unknown":
                    logging.warning(f"Unknown body for photo {photo['path']}: {body}")
                if photo['lens'] == "Unknown":
                    logging.warning(f"Unknown lens for photo {photo['path']}: {lens}")

                if "desc" in photo:
                    photo["desc"] = photo["desc"].replace('"', '&quot;')

        photos_md = ""
        for section, photos in data["photos"].items():
            photos_md += f"\n\n## {section}\n\n"
            photos_md += template.render(
                photos=photos, equipment=data['equipment'])

        return markdown.replace("::: photos", photos_md)
