--[[
  p2kb-platform-crossref.lua  —  P2KB platform cross-reference auto-linker

  Turns in-prose references to document structure into clickable internal links:
    "Chapter 8"   -> the Chapter 8 header
    "Appendix C"  -> the Appendix C header
    "Section 8.2" -> the 8.2 header
    "Erratum E3"  -> the "Erratum E3: ..." header (errata manuals)
    "§8.2"        -> the 8.2 header

  Two passes over the document:
    Pass 1  harvests every header's auto-generated identifier, keyed by chapter
            number / appendix letter / leading section number.
    Pass 2  rewrites matching inline runs inside Para/Plain blocks — AND inside
            table cells (Table handler) — into Links whose target is the
            harvested anchor.

  FILTER ORDER MATTERS (table cells).  A platform table filter that rewrites a
  Table into a RawBlock of LaTeX (p2kb-platform-tables) FLATTENS every cell's
  inlines to a string, after which this filter can no longer see or link them.
  So for table-borne refs to become clickable, crossref MUST run BEFORE the
  tables filter in request.json `lua_filters`. When it does, the explicit Table
  handler below (and pandoc's normal descent into cell Para/Plain) links the
  cells while the Table AST still exists. If a manual instead lists crossref
  AFTER tables, the Table nodes are already gone → the Table handler simply
  never matches (a harmless no-op) and only prose refs link.

  SAFE BY DESIGN:
    * Only links a reference whose target header actually EXISTS in this document;
      an unmatched "Chapter 99" / "§99.9" stays plain text.
    * Headers are never rewritten (no self-links inside titles).
    * Rewrites prose inside Para/Plain and descends into inline containers
      (Emph/Strong/Span/Quoted/...), so refs inside *italic* "see also" lines link
      too. It does NOT recurse into a Link (no double-wrapping an existing markdown
      link) or into Code/Math.
    * Table-cell rewriting is idempotent with pandoc's own descent: a cell
      already carrying a Link is left untouched (rewrite skips Link inlines), so
      the explicit Table handler never double-wraps.
    * Pandoc strips leading numbers from section identifiers, so we map the section
      NUMBER -> the real identifier pandoc assigned (never guess the anchor text).
    * ROBUST TO SOURCE LINE-WRAPPING: the separator between the keyword and its
      number may be a Space or a SoftBreak. A reference that happens to straddle a
      line break in the author's markdown still links. Before 2026-08-23 it did not,
      and the miss was SILENT — the build reports nothing when a reference fails to
      link, so it is only ever caught by counting links in the rendered PDF.

  KEPT ON ONE LINE (Para/Plain and table cells). "Chapter 6", "Figure 2.1" and the
  like never part at a line end, whether or not they link. A "/", an arrow, a
  middle dot or a dash standing between two words stays with the word before it. A product
  name in KEEP_NAMES never breaks at its own hyphens; in a table cell the name is
  left as text, because the tables filter measures a cell by its text.

  ADOPTION (platform note): opt-in per manual via request.json `lua_filters`.
  Auto-linking can mis-fire (e.g. a manual using "Chapter N" to mean another
  document, or a stray "Section 1.2" in code prose), so each manual must be
  VISUALLY AUDITED for cross-ref behavior the next time it is released. See
  engineering/document-production/CROSSREF-FILTER-ADOPTION.md.
]]

local chapters   = {}   -- ["8"]  = "chapter-8-frequency-generation-nco"
local appendices = {}   -- ["C"]  = "appendix-c-..."
local sections   = {}   -- ["8.2"]= the identifier pandoc assigned to that header
local errata     = {}   -- ["3"]  = "ch-e3"  (an errata manual's "# Erratum E3: ..." heading)

local NBSP = "\194\160"  -- U+00A0, a space no line breaks at
local NUMBERED = {
  Chapter = true, Ch = true, Appendix = true, Section = true, Erratum = true,
  Figure = true, Table = true, Part = true, Recipe = true,
}
local SEPARATOR = { ["/"] = true, ["→"] = true, ["·"] = true, ["—"] = true }
local KEEP_NAMES = { "PNut-Term-TS", "PNut-TS" }

-- ---------- Pass 1: harvest header identifiers ----------
local function harvest(h)
  local id = h.identifier
  if not id or id == "" then return nil end
  local txt = pandoc.utils.stringify(h.content)
  local c = txt:match("^Chapter%s+(%d+)")
  if c then chapters[c] = id end
  local a = txt:match("^Appendix%s+([A-Za-z])")
  if a then appendices[a:upper()] = id end
  local e = txt:match("^Erratum%s+E(%d+)")
  if e then errata[e] = id end
  local s = txt:match("^(%d+%.%d[%d%.]*)")
  if s then sections[s] = id end
  return nil
end

-- ---------- Pass 2 helpers ----------
local function mklink(inls, id)
  return pandoc.Link(inls, "#" .. id)
end

-- keyword + following token text -> (id, core, trailing) or nil
local function resolve(keyword, tok)
  if keyword == "Chapter" or keyword == "Ch" then
    local num, rest = tok:match("^(%d+)(.*)$")
    if num and chapters[num] then return chapters[num], num, rest end
  elseif keyword == "Appendix" then
    local let, rest = tok:match("^([A-Za-z])(.*)$")
    if let and appendices[let:upper()] then return appendices[let:upper()], let, rest end
  elseif keyword == "Section" then
    local num, rest = tok:match("^(%d+%.%d[%d%.]*)(.*)$")
    if num and sections[num] then return sections[num], num, rest end
  elseif keyword == "Erratum" then
    -- "Erratum E3" -> the "# Erratum E3: ..." heading (P2 Errata numbers its
    -- chapters by erratum; the pagination filter recognises the same heading)
    local num, rest = tok:match("^E(%d+)(.*)$")
    if num and errata[num] then return errata[num], "E" .. num, rest end
  end
  return nil
end

-- inline containers we descend INTO (refs are often inside *italic* summary lines,
-- **bold**, spans, etc.). We deliberately do NOT recurse into Link (avoid double-
-- wrapping an existing link) or Code/Math (no linkable prose there).
local CONTAINER = {
  Emph = true, Strong = true, Underline = true, Strikeout = true,
  Superscript = true, Subscript = true, SmallCaps = true, Span = true, Quoted = true,
}

-- A numbered word and its number, and a separator and the word before it, share a line.
local function bind_spaces(inlines)
  for i = 2, #inlines - 1 do
    local sep, prev, nxt = inlines[i], inlines[i-1], inlines[i+1]
    if (sep.t == "Space" or sep.t == "SoftBreak") and nxt.t == "Str" then
      local word = prev.t == "Str" and prev.text:match("(%a+)$")
      local numbered = word and NUMBERED[word]
        and (nxt.text:match("^%d") or nxt.text:match("^%u%p*$") or nxt.text:match("^[IVX]+%p*$"))
      if SEPARATOR[nxt.text] or numbered then
        inlines[i] = pandoc.Str(NBSP)
      end
    end
  end
  return inlines
end

-- A product name is set in a box, so it never breaks at its hyphens.
local function keep_names(inlines)
  local out = {}
  for _, el in ipairs(inlines) do
    local rest = el.t == "Str" and el.text or nil
    if rest then
      while rest ~= "" do
        local first, last
        for _, name in ipairs(KEEP_NAMES) do
          local s, e = rest:find(name, 1, true)
          if s and (not first or s < first) then first, last = s, e end
        end
        if not first then break end
        if first > 1 then out[#out+1] = pandoc.Str(rest:sub(1, first - 1)) end
        out[#out+1] = pandoc.RawInline("latex", "\\mbox{" .. rest:sub(first, last) .. "}")
        rest = rest:sub(last + 1)
      end
      if rest ~= "" then out[#out+1] = pandoc.Str(rest) end
    else
      out[#out+1] = el
    end
  end
  return out
end

local function rewrite(inlines, in_cell)
  local out, i, n = {}, 1, #inlines
  while i <= n do
    local el = inlines[i]
    local handled = false

    if el.t == "Str" then
      -- Form A: keyword + Space + token  (Chapter 8 / Appendix C / Section 8.2)
      -- allow a leading-punct prefix on the keyword token, e.g. "(Chapter"
      local pfx, kw = el.text:match("^(.-)(%a+)$")
      -- The separator may be a Space OR a SoftBreak: if the AUTHOR'S SOURCE happens
      -- to wrap the line between the keyword and its number, pandoc emits
      -- Str "(Chapter" · SoftBreak · Str "7)," and a Space-only test misses it.
      -- That failure is SILENT — nothing in the build reports a reference that did
      -- not link — and the trigger (source line-wrapping) is invisible to the author.
      local sep = inlines[i+1]
      if kw and (kw == "Chapter" or kw == "Ch" or kw == "Appendix" or kw == "Section"
                 or kw == "Erratum")
         and sep and (sep.t == "Space" or sep.t == "SoftBreak")
         and inlines[i+2] and inlines[i+2].t == "Str" then
        local id, core, rest = resolve(kw, inlines[i+2].text)
        if id then
          if pfx ~= "" then out[#out+1] = pandoc.Str(pfx) end
          out[#out+1] = mklink({ pandoc.Str(kw .. NBSP .. core) }, id)
          if rest and rest ~= "" then out[#out+1] = pandoc.Str(rest) end
          i, handled = i + 3, true
        end
      end

      -- Form B: "§8.2" as one token, possibly with surrounding punctuation
      if not handled then
        local pre, snum, post = el.text:match("^(.-)§(%d+%.%d[%d%.]*)(.*)$")
        if snum and sections[snum] then
          if pre ~= "" then out[#out+1] = pandoc.Str(pre) end
          out[#out+1] = mklink({ pandoc.Str("§" .. snum) }, sections[snum])
          if post ~= "" then out[#out+1] = pandoc.Str(post) end
          i, handled = i + 1, true
        end
      end
    elseif CONTAINER[el.t] and el.content then
      el.content = rewrite(el.content, in_cell)   -- descend into italics/bold/spans
    end

    if not handled then out[#out+1] = el; i = i + 1 end
  end
  out = bind_spaces(out)
  if in_cell then return out end
  return keep_names(out)
end

local function do_block(el)
  el.content = rewrite(el.content)
  return el
end

-- Rewrite references inside every cell of a Table. A cell's `contents` is a list
-- of Blocks (usually a single Plain); we relink the inlines of each Para/Plain.
-- This makes table-borne refs (e.g. a "Quick Mode Selection" matrix's "Ch 8"
-- cells) clickable — but ONLY when crossref runs before the tables filter, so
-- the Table AST still exists (see FILTER ORDER note in the header). Idempotent:
-- rewrite() passes existing Link inlines through untouched.
local function relink_cell(cell)
  for _, blk in ipairs(cell.contents) do
    if blk.t == "Para" or blk.t == "Plain" then
      blk.content = rewrite(blk.content, true)
    end
  end
end

local function do_table(tbl)
  local function do_rows(rows)
    if not rows then return end
    for _, row in ipairs(rows) do
      for _, cell in ipairs(row.cells) do relink_cell(cell) end
    end
  end
  if tbl.head then do_rows(tbl.head.rows) end
  for _, body in ipairs(tbl.bodies) do
    do_rows(body.head)   -- intermediate (row-group) head rows, if any
    do_rows(body.body)
  end
  if tbl.foot then do_rows(tbl.foot.rows) end
  return tbl
end

return {
  { Header = harvest },                                   -- pass 1: build the anchor maps
  { Para = do_block, Plain = do_block, Table = do_table },-- pass 2: link prose + table-cell references
}
