"""Read compiler CSS syntax through checked cells in the current document."""

from ._selector_tokens import class_token

_ASCII_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")
_ASCII_UPPER = str.maketrans("abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
_KIND, _TEXT, _NAME, _PARENT, _CHILDREN = range(5)


def _nodes(data):
    reference = data.get()
    if reference is None:
        return None
    storage = reference.get()._read(0)
    return None if storage is None else storage.get().cells


def _at(nodes, index):
    if nodes is None or not (0 <= index < len(nodes)) or int(index) != index:
        return None
    return nodes[int(index)].get()


def node(data, index):
    number = index.get()
    if number < 0:
        return None
    return _at(_nodes(data), number)


def _field(nodes, number, name, *, literal=False):
    reference = _at(nodes, number)
    if reference is None:
        return None
    parent = reference.get()
    if parent._read(_KIND) != "object":
        return None
    children = parent._read(_CHILDREN)
    if children is None:
        return None
    for entry in children.get().cells:
        position = entry.get()
        child = _at(nodes, position)
        if child is None:
            return None
        if child.get()._read(_NAME) == (name if literal else name.get()):
            return position
    return -1.0


def field(data, index, name):
    return _field(_nodes(data), index.get(), name)


def _read_kind(reference, required, slot):
    if reference is None:
        return None
    record = reference.get()
    return record._read(slot) if record._read(_KIND) == required else None


def text(data, index):
    return _read_kind(node(data, index), "string", _TEXT)


def items(data, index):
    return _read_kind(node(data, index), "array", _CHILDREN)


def string(data, index, key):
    nodes = _nodes(data)
    position = _field(nodes, index.get(), key)
    if position is None or position < 0:
        return None
    return _read_kind(_at(nodes, position), "string", _TEXT)


def identifier(value):
    text = value.get()
    if "\\" in text or "|" in text:
        return None
    return text


def word(value, wanted):
    # CSS whitespace excludes vertical tab and non-breaking spaces.
    text = value.get()
    if not text or not text.isascii():
        return None
    return class_token(text, wanted.get())


def ascii_lower(value):
    return value.get().translate(_ASCII_LOWER)


def ascii_upper(value):
    return value.get().translate(_ASCII_UPPER)


def _dom_node(document, index):
    if document is None or index < 0:
        return None
    storage = document.get()._read(1)
    return None if storage is None else _at(storage.get().cells, index)


def dom_node(document, index):
    return _dom_node(document.get(), index.get())


def _syntax_text(nodes, position, name):
    field = _field(nodes, position, name, literal=True)
    if field is None or field < 0:
        return None
    return _read_kind(_at(nodes, field), 'string', _TEXT)


def match_at(observation, data, tokens, end, document, index):
    """Match one simple selector. Complex selectors keep the source traversal."""
    number = index.get()
    if number < 0:
        return False
    reference = _dom_node(document.get(), number)
    if reference is None:
        return None
    element = reference.get()
    tag = element._read(2)
    if tag == '':
        return False
    if end.get() != 1:
        return None
    token_list = tokens.get()
    if token_list is None or not token_list.get().cells:
        return None
    token = token_list.get().cells[0].get()
    nodes = _nodes(data)
    kind = _syntax_text(nodes, token, 'type')
    if kind not in ('ClassSelector', 'IdSelector', 'TypeSelector'):
        return None
    # A non-subject read must record tree dependencies even when a type
    # selector needs no attributes. The source traversal owns those edges.
    reads = observation.get()
    if reads is None:
        return None
    subject = reads.get()._read(0)
    if subject >= 0 and subject != number:
        return None
    if kind != 'TypeSelector':
        attributes = element._read(8)
        if attributes is None:
            return None
        key = 'class' if kind == 'ClassSelector' else 'id'
        text = None
        for entry in attributes.get().cells:
            attribute = entry.get()
            if attribute is None:
                return None
            record = attribute.get()
            if record._read(3) != '':
                return None
            if record._read(0) == key:
                text = record._read(1)
                break
    name = _syntax_text(nodes, token, 'name')
    if name is None or '\\' in name or '|' in name:
        return None
    if kind == 'TypeSelector':
        if name == '*':
            return True
        if element._read(3) == 'http://www.w3.org/1999/xhtml':
            name = name.translate(_ASCII_LOWER)
        return tag == name
    if text is None:
        return False
    if kind == 'IdSelector':
        return text == name
    return class_token(text, name)


def declaration_name(data, declaration):
    """CSS custom properties preserve case. All other names fold ASCII only."""
    nodes = _nodes(data)
    index = _field(nodes, declaration.get(), 'property', literal=True)
    if index is None or index < 0:
        return None
    name = _read_kind(_at(nodes, index), 'string', _TEXT)
    if name is None or name.startswith('--'):
        return name
    return name.translate(_ASCII_LOWER)
