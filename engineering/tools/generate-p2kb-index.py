#!/usr/bin/env python3
"""
Generate p2kb-index.json - Master index for P2 Knowledge Base YAML files.

This script creates a key→path index with category groupings for all YAML content
in deliverables/ai/P2/.

Version 3.2.0 adds categories section for navigation support.
Version 3.3.0 adds single-value aliases for instruction/method lookup.
Version 3.4.0 changes aliases to arrays - preserves ALL matches (e.g., ABS → [PASM2, Spin2]).
Version 3.5.0 adds per-entry sha256 (of the git blob) for cache-integrity verification.
Version 3.6.0 adds `delivery_filter` -- the provenance-removal rule every receiver applies
(engineering/tools/p2kb-mcp/MCP-DELIVERY-FILTER-HANDOFF.md §3). DELIVERY_FILTER below is
the single source of that rule.

Keys follow the naming convention: p2kb + Category + Name in CamelCase.

Example keys:
  - p2kbPasm2Mov (PASM2 MOV instruction)
  - p2kbSpin2Abs (Spin2 ABS method)
  - p2kbArchCog (Architecture cog.yaml)
  - p2kbSmartPinUart (Smart Pin UART mode)

Git mtime is used for version tracking - no manual version numbers needed.
"""

import gzip
import hashlib
import json
import re
import subprocess
import yaml
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Set, List, Optional, Tuple


# The delivery filter's rule -- the ONE place it is defined. Receivers (the p2kb-mcp
# server, fetch-kb-file.sh/.ps1, the release gates) read it from the published index
# rather than holding their own copy: a copy per receiver is what let F-439 happen.
# Contract: MCP-DELIVERY-FILTER-HANDOFF.md §3 (format 1). The list does not grow to
# chase provenance into new keys -- that is fixed in the KB (Stephen, 2026-10-04, F-545).
# One name added 2026-10-10 (Stephen): scrape_tracking, the OBEX/Quick Bytes scraper
# bookkeeping -- tracking stays in the YAML and the filter removes it.
DELIVERY_FILTER = {
    'format': 1,
    'remove_fields': sorted([
        'documentation_level', 'documentation_source', 'enhancement_source',
        'last_updated', 'manual_extraction_date', 'scrape_tracking', 'source',
        'source_reference', 'sources', 'verified_against',
    ]),
    'remove_column0_comments': True,
}

FIELD_NAME_RE = re.compile(r'^[A-Za-z0-9_]+$')


def validate_delivery_filter(rule: Dict[str, Any]) -> None:
    """Refuse a rule a format-1 receiver would refuse (agreement §3)."""
    if set(rule) != {'format', 'remove_fields', 'remove_column0_comments'}:
        raise ValueError(f"delivery_filter keys must be exactly format/remove_fields/"
                         f"remove_column0_comments, got {sorted(rule)}")
    if type(rule['format']) is not int or rule['format'] != 1:
        raise ValueError(f"delivery_filter.format must be the integer 1, got {rule['format']!r}")
    if type(rule['remove_column0_comments']) is not bool:
        raise ValueError("delivery_filter.remove_column0_comments must be a boolean")
    fields = rule['remove_fields']
    if not isinstance(fields, list) or not fields:
        raise ValueError("delivery_filter.remove_fields must be a non-empty list")
    for name in fields:
        if not isinstance(name, str) or not FIELD_NAME_RE.match(name):
            raise ValueError(f"delivery_filter field {name!r} is not a literal key name")
    if len(set(fields)) != len(fields):
        raise ValueError("delivery_filter.remove_fields lists a name twice")


def delivery_filter_rule_id(rule: Dict[str, Any]) -> str:
    """rule_id per agreement §3.1: SHA-256 of the canonical text, lowercase hex."""
    text = (f"p2kb-delivery-filter\n"
            f"format={rule['format']}\n"
            f"remove_fields={','.join(rule['remove_fields'])}\n"
            f"remove_column0_comments={'true' if rule['remove_column0_comments'] else 'false'}\n")
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def to_camel_case(name: str) -> str:
    """Convert a name to CamelCase, handling various input formats."""
    # Remove file extension
    name = re.sub(r'\.yaml$', '', name, flags=re.IGNORECASE)

    # Replace hyphens, underscores, dots with spaces for splitting
    name = re.sub(r'[-_.]', ' ', name)

    # Split on spaces and capitalize each word
    words = name.split()

    # Handle special cases and capitalize
    result = ''
    for word in words:
        if word:
            # Keep acronyms uppercase if they're already uppercase
            if word.isupper() and len(word) > 1:
                result += word
            else:
                result += word.capitalize()

    return result


# Top-level scalar fields in which a file states its OWN NAME. Each is harvested
# as a lookup key, because a name a file carries but the index does not is a name
# no agent can search by.
#
# F-401 (2026-09-05): before this list existed the harvester read four fields only
# (aliases / pattern_id / instruction / method), and the measured consequence was
# that 0 of the 62 pure-symbol Spin2 names -- `:=` `==` `+/` `+//` `<=>` `+<=>`
# `#>` `<#` `@` `@@` `^@` `~` `~~` `??` and the rest -- appeared in the index in
# any form. A symbolic token cannot reach the index the other way either: the
# per-file key is derived from the path, so op_addlteqgt.yaml becomes
# p2kbSpin2OpOpAddlteqgt and the token `+<=>` survives nowhere. `p2kb_find("+//")`
# matched nothing and fell back to dumping all 59 categories. (Record of 2026-09-05:
# `+<=>` was later found to be no Spin2 operator and its file deleted -- F-547.)
#
# Punctuation is safe on both sides and this was verified before the change, not
# assumed: the table already held 161 punctuated keys and the resolver returned
# `"resolved_from": "#32201"` for a bare-symbol query. No matcher change is owed.
#
# `group:` is deliberately NOT here: 11 files carry it and they hold 2 distinct
# values between them, so it yields collisions rather than lookups.
NAME_FIELDS = (
    # symbolic — the tokens an agent actually reads in Spin2 source
    'operator',        # 74 files: + +/ +// <=> #> <# ... and word-forms (ADDBITS)
    'symbol',          # 13 files: $ $$ @ @@ ^@ % . .. ` _
    'directive',       # 37 files: #DEFINE #IFDEF #PRAGMA EXPORTDEF ...
    # word-named things that simply were not being read
    'keyword',         # 37 files: ABORT CASE_FAST LOOKDOWNZ ...
    'register',        # 17 files: DIRA IJMP1 TASKHLT ...
    'command',         # 4 files: DEBUG PC_KEY PC_MOUSE DLY
    'concept',         # 46 files
    'name',            # 64 files
    'component',       # 46 files
    'component_name',  # 8 files
    'id',              # 10 files: slug identifiers
    'title',           # 90 files: descriptive, exact-match value only
    # 2026-09-05 second pass: the field a file uses to name itself follows its
    # SUBTREE's convention, not one house style, so the first list still left 19
    # files dark that were naming themselves plainly all along -- CLKFREQ under
    # `variable:`, Operator Precedence under `topic:`, Inline PASM2 under
    # `construct:`. Every value below was read before the field was added.
    'variable',        # 3 files: CLKFREQ CLKMODE VARBASE
    'construct',       # 11 files: ABORT CASE Inline PASM2 Method Definitions ...
    'feature',         # 3 files: Conditional DEBUG, Preprocessor System ...
    'fundamental',     # 3 files: Case Sensitivity, Identifier Rules ...
    'topic',           # 1 file: Operator Precedence
    'statement',       # 1 file: DEBUG
    'formatter',       # 1 file: C_Z
    'register_name',   # 1 file: PTRA
    'manifest_type',   # 1 file: pattern_index
    # NOT harvested, and the reason is worth keeping: `fundamental_concept:`
    # holds multi-paragraph prose, not a name, so it would put an entire essay
    # in the alias table. `registers:` is a nested structure, not a scalar.
)


def harvest_aliases_from_yaml(yaml_path: Path, index_key: str) -> Tuple[Dict[str, str], Optional[str]]:
    """
    Harvest aliases from a YAML file.

    Alias sources:
    1. 'aliases' field - explicit list of aliases (e.g., aliases: ["PINH"])
    2. 'pattern_id' field - pattern identifier for combines_with references
    3. 'instruction' field - PASM2 mnemonic for instruction lookups
    4. 'method' field - Spin2 method name for method lookups
    5. every field in NAME_FIELDS - the name the file states for itself (F-401)

    Returns (alias -> index_key, error) where error is None on success and a
    human-readable reason otherwise. A file that cannot be read still gets a path
    and a sha256 in the index, so a swallowed failure here does not remove the
    entry -- it removes every way of FINDING it, silently. That is F-376's third
    silent exit-0, and it is why this returns the reason instead of `pass`.
    """
    aliases = {}

    try:
        with open(yaml_path, 'r', encoding='utf-8') as f:
            content = yaml.safe_load(f)

        if not isinstance(content, dict):
            # A non-mapping document has no fields to harvest. This is a real
            # shape, not a failure, so it is reported as neither.
            return aliases, None

        # Source 1: Explicit aliases field
        if 'aliases' in content:
            alias_list = content['aliases']
            if isinstance(alias_list, list):
                for alias in alias_list:
                    if isinstance(alias, str) and alias.strip():
                        # Store both as-is and uppercase
                        aliases[alias.strip()] = index_key
                        aliases[alias.strip().upper()] = index_key

        # Source 2: pattern_id field (for pattern files)
        if 'pattern_id' in content:
            pattern_id = content['pattern_id']
            if isinstance(pattern_id, str) and pattern_id.strip():
                aliases[pattern_id.strip()] = index_key
                # Also add lowercase version
                aliases[pattern_id.strip().lower()] = index_key

        # Source 3: instruction field (for PASM2 instructions)
        if 'instruction' in content:
            instruction = content['instruction']
            if isinstance(instruction, str) and instruction.strip():
                mnemonic = instruction.strip().upper()
                aliases[mnemonic] = index_key
                # Also lowercase
                aliases[mnemonic.lower()] = index_key

        # Source 4: method field (for Spin2 methods)
        if 'method' in content:
            method = content['method']
            if isinstance(method, str) and method.strip():
                method_name = method.strip().upper()
                aliases[method_name] = index_key
                aliases[method_name.lower()] = index_key

        # Source 5: the name the file states for itself (F-401).
        # Stored verbatim AND uppercased, matching the treatment the explicit
        # `aliases` list already gets. For a pure-symbol value the two coincide,
        # which is harmless -- dict assignment collapses them.
        for field in NAME_FIELDS:
            value = content.get(field)
            if isinstance(value, str) and value.strip():
                value = value.strip()
                aliases[value] = index_key
                aliases[value.upper()] = index_key

    except Exception as e:
        return {}, f"{type(e).__name__}: {e}"

    return aliases, None


class GitUnavailable(RuntimeError):
    """git could not be RUN. Distinct from git running and having no answer."""


def assert_git_usable(repo_root: Path) -> None:
    """Prove git can answer in this tree BEFORE building an index from it.

    Both helpers below fall back on failure -- get_git_mtime() to filesystem
    mtime, get_git_blob_sha256() to working-tree bytes. Those fallbacks are
    correct for a NEVER-COMMITTED file, which is what they were written for.
    They are silently WRONG for a git that simply could not run: every
    timestamp would become a filesystem mtime, and every published sha256 would
    be of working-tree bytes rather than the committed blob that
    raw.githubusercontent.com actually serves -- and consumers verify against
    that hash to detect a stale or poisoned cache. A per-call return code
    cannot tell the two apart, because "no such path in HEAD" and "git is
    broken" both exit 128.

    So the two cases are separated ONCE, here, by proving git works at all.
    Past this point a per-file failure means the file is genuinely not in HEAD
    and the fallback is the right answer. If git cannot run, this raises rather
    than emitting an index whose timestamps and hashes are quietly fictional.

    (History: the failure this guards was first met as an intermittent "dubious
    ownership" refusal in the devcontainer. That cause is closed -- the image
    carries a system-scope `safe.directory=/workspaces/*`, see
    .devcontainer/Dockerfile -- so the per-subprocess environment workaround
    that used to sit here is gone. The guard is not: closing one cause does not
    make a silent fallback safe.)
    """
    try:
        out = subprocess.run(['git', '-C', str(repo_root), 'rev-parse',
                              '--verify', 'HEAD'],
                             capture_output=True, text=True)
    except OSError as e:                      # git missing / not executable
        raise GitUnavailable(f"cannot execute git: {e}") from e
    if out.returncode != 0:
        raise GitUnavailable(
            f"git cannot read {repo_root} (rev-parse HEAD exited "
            f"{out.returncode}): {(out.stderr or '').strip()}\n"
            "Refusing to build the index: every mtime would silently become a "
            "filesystem mtime and every sha256 would be of working-tree bytes.")


def get_git_mtime(filepath: Path) -> int:
    """Get the git commit timestamp for a file (Unix timestamp)."""
    try:
        result = subprocess.run(
            ['git', 'log', '-1', '--format=%ct', '--', str(filepath)],
            capture_output=True,
            text=True,
            cwd=filepath.parent
        )
        if result.returncode == 0 and result.stdout.strip():
            return int(result.stdout.strip())
    except Exception:
        pass

    # Fallback to filesystem mtime if git fails
    return int(filepath.stat().st_mtime)


def get_git_blob_sha256(repo_rel_path: str) -> str:
    """SHA-256 (lowercase hex) of the file's committed git blob bytes.

    Hashes `git show HEAD:<path>` — the exact bytes raw.githubusercontent.com
    serves — NOT the working-tree file, so the hash is immune to working-tree
    line-ending / BOM normalization. Consumers verify by hashing the raw HTTP
    response BEFORE any metadata filtering; a mismatch means a stale/poisoned
    cache. Falls back to working-tree bytes for never-committed files.
    """
    try:
        result = subprocess.run(
            ['git', 'show', f'HEAD:{repo_rel_path}'],
            capture_output=True
        )
        if result.returncode == 0:
            return hashlib.sha256(result.stdout).hexdigest()
    except Exception:
        pass

    # Fallback: hash working-tree bytes (never-committed file)
    try:
        return hashlib.sha256(Path(repo_rel_path).read_bytes()).hexdigest()
    except Exception:
        return ""


def get_category_prefix(rel_path: Path) -> str:
    """Determine the category prefix based on file path."""
    parts = rel_path.parts

    if len(parts) < 2:
        return ''

    # Handle language files (pasm2, spin2)
    if 'language' in parts:
        idx = parts.index('language')
        if idx + 1 < len(parts):
            lang = parts[idx + 1]
            if lang == 'pasm2':
                return 'Pasm2'
            elif lang == 'spin2':
                # Include subcategory for spin2
                if idx + 2 < len(parts):
                    subcat = parts[idx + 2]
                    subcat_map = {
                        'keywords': 'Spin2Kw',
                        'operators': 'Spin2Op',
                        'methods': 'Spin2',
                        'registers': 'Spin2Reg',
                        'assembly-directives': 'Spin2Asm',
                        'debug-commands': 'Spin2Dbg',
                        'special-symbols': 'Spin2Sym',
                        'system-variables': 'Spin2Var',
                        'constructs': 'Spin2'
                    }
                    return subcat_map.get(subcat, 'Spin2')
                return 'Spin2'

    # Handle architecture files
    if 'architecture' in parts:
        return 'Arch'

    # Handle hardware
    if 'hardware' in parts:
        idx = parts.index('hardware')
        if idx + 1 < len(parts):
            hw_type = parts[idx + 1]
            return 'Hw' + to_camel_case(hw_type)
        return 'Hw'

    # Handle code-examples
    if 'code-examples' in parts:
        return 'Example'

    # Handle community
    if 'community' in parts:
        return 'Community'

    # Handle guides
    if 'guides' in parts:
        return 'Guide'

    # Handle tools
    if 'tools' in parts:
        return 'Tools'

    # Handle application notes (companion YAMLs for the app-note documents)
    if 'application-notes' in parts:
        return 'AppNote'

    # Default: use first significant directory
    for part in parts:
        if part not in ['P2', '.']:
            return to_camel_case(part)

    return ''


def generate_key(rel_path: Path, existing_keys: Set[str]) -> str:
    """Generate a unique key for a YAML file."""
    prefix = get_category_prefix(rel_path)
    filename = rel_path.name
    name = to_camel_case(filename)

    # Build the key
    key = f"p2kb{prefix}{name}"

    # Handle collisions by adding more path context
    if key in existing_keys:
        # Add parent directory to disambiguate
        if len(rel_path.parts) > 1:
            parent = to_camel_case(rel_path.parts[-2])
            key = f"p2kb{prefix}{parent}{name}"

    return key


def load_category_definitions(base_path: Path) -> Optional[Dict]:
    """Load category definitions from p2kb-categories.json."""
    cat_file = base_path / "engineering" / "tools" / "p2kb-categories.json"
    if cat_file.exists():
        with open(cat_file, 'r') as f:
            return json.load(f)
    return None


def build_categories(files: Dict[str, Any], cat_defs: Optional[Dict]) -> Dict[str, List[str]]:
    """Build categories section mapping category names to arrays of keys."""
    categories = {}

    if not cat_defs:
        return categories

    # Build reverse lookup: filename base -> key
    file_to_key = {}
    for key, info in files.items():
        path = info['path']
        # Extract filename without extension
        filename = Path(path).stem.lower()
        file_to_key[filename] = key

        # Also map with underscores replaced by nothing (for matching)
        filename_normalized = filename.replace('_', '').replace('-', '')
        file_to_key[filename_normalized] = key

    # Process PASM2 categories
    if 'pasm2' in cat_defs:
        for cat_name, cat_info in cat_defs['pasm2'].items():
            if cat_name.startswith('_'):
                continue
            full_cat_name = f"pasm2_{cat_name}"
            categories[full_cat_name] = []

            if 'files' in cat_info:
                for filename in cat_info['files']:
                    # Try PASM2-specific prefixes first to avoid matching Spin2 keys
                    potential_keys = [
                        f"p2kbPasm2{to_camel_case(filename)}",
                        f"p2kbPasm2Reg{to_camel_case(filename)}"  # For registers/ subdirectory
                    ]
                    key = None
                    for potential_key in potential_keys:
                        if potential_key in files:
                            key = potential_key
                            break
                    # Fallback to file_to_key lookup only if no PASM2 prefix match
                    if not key:
                        key = file_to_key.get(filename.lower())
                    if key and key.startswith('p2kbPasm2'):  # Only add PASM2 keys
                        categories[full_cat_name].append(key)

    # Process architecture categories
    if 'architecture' in cat_defs:
        for cat_name, cat_info in cat_defs['architecture'].items():
            if cat_name.startswith('_'):
                continue
            full_cat_name = f"architecture_{cat_name}"
            categories[full_cat_name] = []

            if 'files' in cat_info:
                for filename in cat_info['files']:
                    # Try to find matching key
                    potential_key = f"p2kbArch{to_camel_case(filename)}"
                    if potential_key in files:
                        categories[full_cat_name].append(potential_key)

    # Process smart pin categories
    if 'smart_pins' in cat_defs:
        for cat_name, cat_info in cat_defs['smart_pins'].items():
            if cat_name.startswith('_'):
                continue
            full_cat_name = f"smart_pins_{cat_name}"
            categories[full_cat_name] = []

            if 'modes' in cat_info:
                for mode in cat_info['modes']:
                    # Smart pin keys include the mode number
                    for key in files:
                        if key.startswith('p2kbArchSmartPin') and mode in key:
                            if key not in categories[full_cat_name]:
                                categories[full_cat_name].append(key)

            if 'files' in cat_info:
                for filename in cat_info['files']:
                    potential_key = f"p2kbArch{to_camel_case(filename)}"
                    if potential_key in files:
                        categories[full_cat_name].append(potential_key)

    # Process Spin2 categories
    if 'spin2' in cat_defs:
        for cat_name, cat_info in cat_defs['spin2'].items():
            if cat_name.startswith('_'):
                continue
            full_cat_name = f"spin2_{cat_name}"
            categories[full_cat_name] = []

            if 'files' in cat_info:
                for filename in cat_info['files']:
                    # Try multiple potential key formats
                    potential_keys = [
                        f"p2kbSpin2{to_camel_case(filename)}",
                        f"p2kbSpin2Kw{to_camel_case(filename)}",
                        f"p2kbSpin2Op{to_camel_case(filename)}",
                        f"p2kbSpin2Dbg{to_camel_case(filename)}",
                        f"p2kbSpin2Reg{to_camel_case(filename)}"
                    ]
                    for potential_key in potential_keys:
                        if potential_key in files:
                            categories[full_cat_name].append(potential_key)
                            break

    # Process guides
    if 'guides' in cat_defs:
        for cat_name, cat_info in cat_defs['guides'].items():
            if cat_name.startswith('_'):
                continue
            full_cat_name = f"guides_{cat_name}"
            categories[full_cat_name] = []

            if 'files' in cat_info:
                for filename in cat_info['files']:
                    potential_key = f"p2kbGuide{to_camel_case(filename)}"
                    if potential_key in files:
                        categories[full_cat_name].append(potential_key)

    # Process hardware categories
    # Hardware keys use a doubled-camelCase form (e.g. p2kbHwAddonAvBreakoutAddonAvBreakout),
    # so resolve via the filename->key reverse lookup rather than reconstructing the key.
    if 'hardware' in cat_defs:
        for cat_name, cat_info in cat_defs['hardware'].items():
            if cat_name.startswith('_'):
                continue
            full_cat_name = f"hardware_{cat_name}"
            categories[full_cat_name] = []

            if 'files' in cat_info:
                for filename in cat_info['files']:
                    key = file_to_key.get(filename.lower())
                    if key and key.startswith('p2kbHw'):
                        categories[full_cat_name].append(key)

    # Quick Bytes articles: the directory is the list, so a new article joins by itself
    categories['quick_bytes'] = [key for key, info in files.items()
                                 if '/community/quick-bytes/' in info['path']]

    # Remove empty categories
    categories = {k: v for k, v in categories.items() if v}

    # Sort keys within each category
    for cat_name in categories:
        categories[cat_name].sort()

    return categories


def generate_index(base_path: Path) -> Dict[str, Any]:
    """Generate the complete index structure."""
    ai_path = base_path / "deliverables" / "ai" / "P2"

    if not ai_path.exists():
        raise FileNotFoundError(f"Knowledge base not found at {ai_path}")

    files = {}
    aliases: Dict[str, List[str]] = {}  # alias -> [index_key, ...] mapping (array-based)
    existing_keys: Set[str] = set()
    collisions = []
    multi_target_aliases = []  # Track aliases with multiple targets
    harvest_failures = []  # F-376: files whose aliases could not be harvested

    # Walk all YAML files
    for yaml_file in sorted(ai_path.rglob("*.yaml")):
        # Skip manifest files
        if yaml_file.name == 'manifest.yaml':
            continue

        # Get relative path from ai/P2/
        rel_path = yaml_file.relative_to(ai_path)

        # Generate key
        key = generate_key(rel_path, existing_keys)

        # Check for collision
        if key in existing_keys:
            collisions.append({
                'key': key,
                'path': str(rel_path),
                'conflict_with': files[key]['path']
            })
            # Make key unique by appending number
            counter = 2
            while f"{key}{counter}" in existing_keys:
                counter += 1
            key = f"{key}{counter}"

        existing_keys.add(key)

        # Get git mtime
        mtime = get_git_mtime(yaml_file)

        # Store full path from repo root
        full_path = f"deliverables/ai/P2/{rel_path}"

        files[key] = {
            'path': full_path,
            'mtime': mtime,
            'sha256': get_git_blob_sha256(full_path)
        }

        # Harvest aliases from this YAML file
        file_aliases, harvest_error = harvest_aliases_from_yaml(yaml_file, key)
        if harvest_error:
            harvest_failures.append({'path': full_path, 'reason': harvest_error})
        for alias, target_key in file_aliases.items():
            if alias not in aliases:
                aliases[alias] = []
            # Only add if not already in the list (avoid duplicates)
            if target_key not in aliases[alias]:
                aliases[alias].append(target_key)

    # A search matches keys and aliases, never category names, so every Quick Bytes
    # article answers to the collection's name as well as its own.
    quick_bytes = [k for k, info in files.items()
                   if '/community/quick-bytes/' in info['path']]
    for alias in ('quick bytes', 'quickbytes', 'quick_bytes'):
        targets = aliases.setdefault(alias, [])
        targets.extend(k for k in quick_bytes if k not in targets)

    # Identify multi-target aliases (for reporting)
    for alias, targets in aliases.items():
        if len(targets) > 1:
            multi_target_aliases.append({
                'alias': alias,
                'targets': targets
            })

    # Load category definitions and build categories
    cat_defs = load_category_definitions(base_path)
    categories = build_categories(files, cat_defs)

    # Sort aliases alphabetically for consistent output
    sorted_aliases = dict(sorted(aliases.items()))

    # Count multi-target aliases
    multi_target_count = len([a for a in sorted_aliases.values() if len(a) > 1])

    validate_delivery_filter(DELIVERY_FILTER)

    # Build index structure
    index = {
        'system': {
            'version': '3.6.0',
            'generated': datetime.now().isoformat(),
            'total_entries': len(files),
            'total_categories': len(categories),
            'total_aliases': len(sorted_aliases),
            'multi_target_aliases': multi_target_count,
            'source': 'deliverables/ai/P2/'
        },
        'delivery_filter': DELIVERY_FILTER,
        'categories': categories,
        'aliases': sorted_aliases,
        'files': files
    }

    # F-376 (third silent exit-0): a file that cannot be harvested is still
    # indexed with a path and a sha256, so it looks present and is unfindable.
    # Refuse to emit an index in that state rather than reporting success over it.
    if harvest_failures:
        print(f"\nFAIL: {len(harvest_failures)} file(s) could not be harvested for aliases.")
        print("      Each would still be indexed with a path and sha256 -- present, but")
        print("      reachable by no name. Fix the file(s) and re-run; this is not advisory.")
        for f in harvest_failures:
            print(f"  - {f['path']}\n      {f['reason']}")
        raise SystemExit(1)

    # Report collisions if any
    if collisions:
        print(f"WARNING: {len(collisions)} key collision(s) detected:")
        for c in collisions:
            print(f"  - {c['key']}: {c['path']} conflicts with {c['conflict_with']}")

    # Report multi-target aliases (informational, not a warning - this is expected)
    if multi_target_aliases:
        print(f"\nINFO: {len(multi_target_aliases)} alias(es) map to multiple targets (both PASM2 and Spin2):")
        # Show first few examples
        for c in multi_target_aliases[:5]:
            print(f"  - '{c['alias']}' -> {c['targets']}")
        if len(multi_target_aliases) > 5:
            print(f"  ... and {len(multi_target_aliases) - 5} more")

    return index


def main():
    """Main entry point."""
    base_path = Path.cwd()

    print("Generating p2kb-index.json v3.6 (array aliases + sha256 cache-integrity + delivery_filter)...")
    print(f"  Source: {base_path / 'deliverables/ai/P2/'}")

    # Timestamps and blob hashes are both DERIVED from git; prove it can answer
    # before emitting an index that would otherwise be quietly fictional.
    assert_git_usable(base_path)

    # Generate the index
    index = generate_index(base_path)

    # Output path
    output_path = base_path / "deliverables" / "ai" / "p2kb-index.json"

    # Write the index, and its .gz from the same bytes: a separate hand-run gzip
    # step was skipped often enough that the committed .gz went stale twice.
    raw = json.dumps(index, indent=2).encode('utf-8')
    output_path.write_bytes(raw)
    gz_path = output_path.with_name(output_path.name + ".gz")
    gz_path.write_bytes(gzip.compress(raw, mtime=0))

    print(f"\n✅ Index generated successfully!")
    print(f"   Output: {output_path}")
    print(f"   Gzip:   {gz_path}")
    print(f"   Total entries: {index['system']['total_entries']}")
    print(f"   Total categories: {index['system']['total_categories']}")
    print(f"   Total aliases: {index['system']['total_aliases']}")
    print(f"   Multi-target aliases: {index['system']['multi_target_aliases']}")
    print(f"   delivery_filter rule_id: {delivery_filter_rule_id(index['delivery_filter'])}")

    # Show alias summary by type
    if index['aliases']:
        # Count alias types
        instruction_aliases = sum(1 for a in index['aliases'] if a.isupper() and len(a) <= 8)
        pattern_aliases = sum(1 for a in index['aliases'] if '_' in a and not a.startswith('_'))
        symbol_aliases = sum(1 for a in index['aliases'] if a.startswith('_'))
        print(f"\n   Alias breakdown (approximate):")
        print(f"     - Instruction/method mnemonics: {instruction_aliases}")
        print(f"     - Pattern IDs: {pattern_aliases}")
        print(f"     - Symbols: {symbol_aliases}")

    # Show category summary
    if index['categories']:
        print(f"\n   Categories:")
        for cat_name, keys in sorted(index['categories'].items()):
            print(f"     - {cat_name}: {len(keys)} keys")


if __name__ == "__main__":
    main()
