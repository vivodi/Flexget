import re
import textwrap
from pathlib import PurePosixPath

from docutils import nodes
from docutils.parsers.rst import Directive, directives
from docutils.statemachine import StringList
from sphinx import addnodes
from sphinx.environment.adapters.toctree import TocTree
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging

logger = logging.getLogger(__name__)


def _get_default_display_name(docname):
    """Return the default display name for a given Sphinx `docname`.

    If the document is `*/index`, return the parent directory name `*`.
    Otherwise, return the filename without extension.
    """
    path = PurePosixPath(docname.replace('\\', '/'))
    base_name = path.stem
    if base_name == 'index' and path.parent.name:
        return path.parent.name
    return base_name


class PluginTableDirective(Directive):
    """Render a plugin table and register its entries in the toctree.

    Basic usage:

        ```{plugintable}
        :caption: Quick Navigation
        :maxdepth: 1

        list/imdb_list : Use movies in your IMDb list.
        daemon/index : Daemon mode documentation (displays as "daemon").
        rss : Parse RSS-feed.
        ```

    Multiline descriptions (using indentation):

        ```{plugintable}
        list/imdb_list : Use movies in your IMDb list.\
            Supports both public and private lists.
        daemon/index : Daemon mode documentation (displays as "daemon").

            Runs FlexGet in the background.
        rss : Parse RSS-feed.
            - Supports RSS 2.0
            - Supports Atom
        ```
    """

    has_content = True
    required_arguments = 0
    optional_arguments = 0
    option_spec = {
        'maxdepth': directives.nonnegative_int,
        'caption': directives.unchanged,
        'hidden': directives.flag,
    }

    def _parse_line(self, line, line_lineno):
        """Parse a single line in the format: path/to/doc : Description text.

        Raises a directive error if the colon or description is missing.
        """
        if ':' not in line:
            raise self.error(
                f'[plugintable] Missing description separator ":" in line: "{line}". '
                f'Expected format: "docname : description" (at line {line_lineno}).'
            )

        doc_path, desc = line.split(':', 1)
        doc_path = doc_path.strip()
        desc = desc.strip()

        if not doc_path:
            raise self.error(
                f'[plugintable] Empty document path before ":" in line: "{line}" (at line {line_lineno}).'
            )

        if not desc:
            raise self.error(
                f'[plugintable] Empty description for target "{doc_path}". '
                f'Please provide a non-empty description after ":" (at line {line_lineno}).'
            )

        return doc_path, desc

    def _parse_desc_into_entry(self, entry_node, desc_lines, start_lineno, source_path):
        # Keep backward compatibility with legacy <br> tags; otherwise pass multiline content to nested_parse
        full_text = '\n'.join(desc_lines)
        if re.search(r'<br\s*/?>', full_text, flags=re.IGNORECASE):
            parts = re.split(r'<br\s*/?>', full_text, flags=re.IGNORECASE)
            for part in parts:
                part = part.strip()
                if not part:
                    continue
                temp_container = nodes.Element()
                rst_lines = StringList([part], items=[(source_path, start_lineno)])
                self.state.nested_parse(rst_lines, self.content_offset, temp_container)
                for child in temp_container.children:
                    entry_node += child
            return

        # Dedent lines after the first while preserving relative indentation (for lists and code blocks)
        first_line = desc_lines[0]
        if len(desc_lines) > 1:
            rest = textwrap.dedent('\n'.join(desc_lines[1:])).splitlines()
            normalized_lines = [first_line, *rest]
        else:
            normalized_lines = [first_line]

        items = [(source_path, start_lineno + i) for i in range(len(normalized_lines))]
        rst_lines = StringList(normalized_lines, items=items)
        self.state.nested_parse(rst_lines, self.content_offset, entry_node)

    def _collect_entries(self):
        """Split directive content into entries by unindented lines.

        Attaches indented continuation lines and intermediate blank lines to the
        preceding description.

        Returns: [(doc_path, desc_lines, start_lineno), ...]
        """
        entries = []
        current = None  # [doc_path, [desc_line, ...], start_lineno]

        for idx, raw_line in enumerate(self.content):
            line_lineno = self.content_offset + idx + 1

            # Blank line: keep when inside an entry to support multiple paragraphs
            if not raw_line.strip():
                if current is not None:
                    current[1].append('')
                continue

            # Indented line: continuation of the current entry's description
            if raw_line[0].isspace():
                if current is None:
                    raise self.error(
                        f'[plugintable] Unexpected indented line without a preceding entry '
                        f'(at line {line_lineno}): "{raw_line}"'
                    )
                current[1].append(raw_line)
                continue

            # Unindented line: start a new entry
            doc_path, desc = self._parse_line(raw_line.strip(), line_lineno)
            current = [doc_path, [desc], line_lineno]
            entries.append(current)

        # Strip trailing blank lines from each entry's description
        cleaned = []
        for doc_path, desc_lines, start_lineno in entries:
            while desc_lines and not desc_lines[-1].strip():
                desc_lines.pop()
            cleaned.append((doc_path, desc_lines, start_lineno))

        return cleaned

    def run(self):
        env = self.state.document.settings.env
        base_doc = env.docname
        source_path = env.doc2path(base_doc)

        seen = set()
        unique_items = []  # Format: [(display_name, docname, desc, line_lineno), ...]

        for doc_path, desc_lines, line_lineno in self._collect_entries():
            docname, _ = env.relfn2path(doc_path, base_doc)

            if docname not in env.found_docs:
                logger.warning(
                    '[plugintable] Document not found: %s',
                    docname,
                    location=(base_doc, line_lineno),
                )
                continue

            if docname not in seen:
                seen.add(docname)
                display_name = _get_default_display_name(docname)
                unique_items.append((display_name, docname, desc_lines, line_lineno))

        unique_items.sort(key=lambda x: x[0].lower())
        docnames = [item[1] for item in unique_items]

        toctree_entries = [(item[0], item[1]) for item in unique_items]

        toctree_node = addnodes.toctree()
        toctree_node['entries'] = toctree_entries
        toctree_node['maxdepth'] = self.options.get('maxdepth', 1)
        toctree_node['glob'] = False
        toctree_node['caption'] = self.options.get('caption')
        toctree_node['hidden'] = True
        toctree_node['includefiles'] = docnames
        toctree_node['numbered'] = False
        toctree_node['titlesonly'] = False
        toctree_node['is_plugintable'] = True

        table = nodes.table()
        table['is_plugintable_table'] = True
        tgroup = nodes.tgroup(cols=2)
        table += tgroup
        tgroup += nodes.colspec(colwidth=25)
        tgroup += nodes.colspec(colwidth=75)
        thead = nodes.thead()
        tbody = nodes.tbody()
        tgroup += thead
        tgroup += tbody

        header = nodes.row()
        header += nodes.entry('', nodes.paragraph(text='Keyword'))
        header += nodes.entry('', nodes.paragraph(text='Description'))
        thead += header

        for display_name, docname, desc, line_lineno in unique_items:
            row = nodes.row()
            row['sort_key'] = display_name.lower()
            row['docname'] = docname

            # Column 1: Render display_name as inline code inside a cross-reference
            entry1 = nodes.entry()
            para1 = nodes.paragraph()
            xref = addnodes.pending_xref(
                '',
                refdomain='std',
                reftype='doc',
                reftarget=f'/{docname}',
                refexplicit=True,
                refdoc=base_doc,
            )
            xref += nodes.literal(display_name, display_name)
            para1 += xref
            entry1 += para1
            row += entry1

            # Column 2: Rich-text parsed description
            entry2 = nodes.entry()
            self._parse_desc_into_entry(entry2, desc, line_lineno, source_path)
            row += entry2

            tbody += row

        if 'hidden' in self.options:
            return [table]
        return [toctree_node, table]


def merge_and_sort_plugintables(app, doctree):
    """Run at priority 100 (before Sphinx's TocTreeCollector at priority 500).

    Merges all `plugintable` toctree nodes on the page into the first one and sorts alphabetically.
    """
    plugintable_nodes = [
        node for node in doctree.findall(addnodes.toctree) if node.get('is_plugintable')
    ]

    if len(plugintable_nodes) > 1:
        primary_toc = plugintable_nodes[0]
        seen_docs = set()
        merged_entries = []

        for node in plugintable_nodes:
            for title, docname in node['entries']:
                # Deduplicate by docname across multiple plugintables on the same page
                if docname not in seen_docs:
                    seen_docs.add(docname)
                    merged_entries.append((title, docname))

        merged_entries.sort(key=lambda x: (x[0] or '').lower())

        primary_toc['entries'] = merged_entries
        primary_toc['includefiles'] = [docname for _, docname in merged_entries]

        for node in plugintable_nodes[1:]:
            node.parent.remove(node)


# Patch Sphinx's `TocTree.resolve` so that any TOC entry generated from a `plugintable`
# renders its link text wrapped in `nodes.literal` (inline code) in the sidebar.
_orig_toctree_resolve = TocTree.resolve


def _patched_toctree_resolve(self, docname, builder, toctree, *args, **kwargs):
    result = _orig_toctree_resolve(self, docname, builder, toctree, *args, **kwargs)
    if result is not None and toctree.get('is_plugintable'):
        plugintable_titles = {title for title, _ in toctree.get('entries', []) if title}
        for ref in result.findall(nodes.reference):
            if (
                len(ref.children) == 1
                and isinstance(ref.children[0], nodes.Text)
                and ref.astext() in plugintable_titles
            ):
                text = ref.astext()
                ref.clear()
                ref += nodes.literal(text, text)
    return result


TocTree.resolve = _patched_toctree_resolve


class PluginTableLiteralTransform(SphinxPostTransform):
    """Wrap resolved plugintable first-column links in `nodes.literal`.

    `StandardDomain._resolve_doc_xref` replaces a `pending_xref`'s children with
    a plain `nodes.inline(classes=['doc'])`, stripping any nested `nodes.literal`.
    Running right after `ReferencesResolver` (priority 10) restores the inline
    code rendering in both HTML and LaTeX outputs.
    """

    default_priority = 20

    def run(self, **kwargs):
        for table in self.document.findall(nodes.table):
            if not table.get('is_plugintable_table'):
                continue
            for tbody in table.findall(nodes.tbody):
                for row in tbody.findall(nodes.row):
                    entries = list(row.findall(nodes.entry))
                    if not entries:
                        continue
                    for ref in entries[0].findall(nodes.reference):
                        text = ref.astext()
                        ref.clear()
                        ref += nodes.literal(text, text)


def setup(app):
    app.add_directive('plugintable', PluginTableDirective)
    app.connect('doctree-read', merge_and_sort_plugintables, priority=100)
    app.add_post_transform(PluginTableLiteralTransform)
    return {'version': '3.9', 'parallel_read_safe': True}
