"""List the tool calls of a transcript whose input names one of the given test programs."""
import json, sys

for line in open(sys.argv[1], errors='replace'):
    try:
        content = json.loads(line)['message']['content']
    except (ValueError, KeyError, TypeError):
        continue
    if not isinstance(content, list):
        continue
    for block in content:
        if not isinstance(block, dict) or block.get('type') != 'tool_use' or block.get('name') not in ('Read', 'Bash'):
            continue
        text = json.dumps(block.get('input'))
        if 'test-bv-28' in text or 'test-bv-32' in text:
            print(block['name'], text[:400])
