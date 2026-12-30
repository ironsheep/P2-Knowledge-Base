-- P2KB PASM2 - Entry Format Filter
-- Purpose: Format instruction entry elements properly:
--   1. Convert Markdown --- to tight LaTeX horizontal rules (minimal spacing)
--   2. Process multiple instruction syntax forms with proper line breaks
--   3. Wrap multi-form syntax blocks in syntaxforms environment for tight spacing
--   4. Keep an entry header, a bold label or a lead-in line with what follows it
--   5. Widen the first two columns of the 39-character binary constant tables
--
-- Version: 1.5
-- Date: 2026-12-27

-- Convert HorizontalRule to a tight LaTeX rule
-- Markdown --- becomes a full-width rule with minimal spacing
function HorizontalRule(elem)
  -- Create a very tight horizontal rule with negative vspace to counter paragraph spacing:
  -- \vspace{-\parskip} - remove paragraph skip above
  -- \vspace{-2pt} - additional tightening
  -- \noindent\rule{\linewidth}{0.4pt} - full-width thin rule
  -- \vspace{-2pt} - minimal space below
  -- \vspace{-\parskip} - remove paragraph skip below
  local tight_rule = pandoc.RawBlock('latex',
    '\\vspace{-\\parskip}\\vspace{-2pt}\\noindent\\rule{\\linewidth}{0.4pt}\\vspace{-2pt}\\vspace{-\\parskip}'
  )
  return tight_rule
end

-- The Constant | Value | Description tables of Appendix F hold a 39-character
-- binary value and names of up to 17 characters. The shared table filter's widths
-- are a little too narrow for both, so the columns print into each other.
function RawBlock(elem)
  if elem.format ~= "latex" then return nil end
  local text, n = elem.text:gsub(
    "Q%[wd=0%.170\\linewidth, l%] Q%[wd=0%.430\\linewidth, l%] Q%[wd=0%.350\\linewidth, l%]",
    "Q[wd=0.205\\linewidth, l] Q[wd=0.460\\linewidth, l] Q[wd=0.280\\linewidth, l]")
  if n > 0 then return pandoc.RawBlock("latex", text) end
  return nil
end

local function is_entry_header(b)
  return b.t == "Div" and (b.classes:includes("instrheader")
    or b.classes:includes("dirheader") or b.classes:includes("constheader"))
end

-- Height in lines of a tblr table, counting the cells whose text wraps. A line of
-- small type holds about 88 characters in the code font and 110 in the text font.
local function tblr_lines(text)
  local per_line = text:find("font=\\ttfamily", 1, true) and 88 or 110
  local widths = {}
  for w in text:gmatch("Q%[wd=(%d*%.?%d+)") do table.insert(widths, tonumber(w)) end
  local body = text:match("\n}%s*\n(.*)$") or text
  local height = 1
  for row in body:gmatch("(.-)\\\\ *\n") do
    row = row:gsub("\\textless", "x"):gsub("\\textgreater", "x"):gsub("\\text%a+%s*{}", "x")
      :gsub("\\&", "x"):gsub("\\%a+%s*{", ""):gsub("[\\{}]", "")
    local col, most = 0, 1
    for cell in (row .. "&"):gmatch("([^&]*)&") do
      col = col + 1
      if widths[col] then
        local chars = utf8.len((cell:gsub("^%s+", ""):gsub("%s+$", ""))) or #cell
        most = math.max(most, math.ceil(chars / (widths[col] * per_line)))
      end
    end
    height = height + 1.5 + 0.9 * (most - 1)
  end
  return math.ceil(height)
end

-- Lines to keep on the page from the block a lead-in introduces. This filter runs
-- after the table and code-coloring filters, so both are usually raw LaTeX here.
local function keep_lines(blk)
  if blk == nil then return 0 end
  if is_entry_header(blk) then
    return 11      -- an entry header with its syntax lines
  elseif blk.t == "CodeBlock" then
    return math.min(select(2, blk.text:gsub("\n", "")) + 3, 12)
  elseif blk.t == "RawBlock" and blk.format == "latex" then
    if blk.text:find("\\begin{Verbatim}", 1, true) then
      return math.min(select(2, blk.text:gsub("\n", "")), 12)
    elseif blk.text:find("\\begin{tblr}", 1, true) then
      -- cannot split across pages, so its whole height counts
      return math.min(tblr_lines(blk.text), 36)
    elseif blk.text:find("\\begin{longt", 1, true) then
      return 8     -- caption, header row and the first rows
    end
  elseif blk.t == "BulletList" or blk.t == "OrderedList" then
    return #blk.content <= 4 and #blk.content + 2 or 3   -- a short list stays whole
  end
  return 3
end

local function is_table_or_code(b)
  if b == nil then return false end
  if b.t == "CodeBlock" then return true end
  return b.t == "RawBlock" and b.format == "latex"
    and (b.text:find("\\begin{Verbatim}", 1, true)
      or b.text:find("\\begin{tblr}", 1, true)
      or b.text:find("\\begin{longt", 1, true)) ~= nil
end

-- Lines taken by a block that only introduces the next one, or nil:
--   a section heading (chapter headings start their own page);
--   a paragraph ending in ":", or a paragraph that is one bold label.
local function leadin_lines(b)
  if b.t == "Header" then
    return b.level >= 2 and 3 or nil
  elseif b.t == "Para" then
    local text = pandoc.utils.stringify(b)
    local all_bold = true
    for _, il in ipairs(b.content) do
      if il.t ~= "Strong" and il.t ~= "Space" and il.t ~= "SoftBreak" then
        all_bold = false
      end
    end
    if all_bold or text:match(":%s*$") then
      return math.ceil(#text / 95) + 1
    end
  end
  return nil
end

-- The reserve an earlier filter put before a heading or a label, in lines.
local function reserve_lines(b)
  if b.t ~= "RawBlock" or b.format ~= "latex" then return nil end
  return tonumber(b.text:match("^\\needspace{(%d+)\\baselineskip}$"))
end

-- Keep a run of headings, labels and lead-in lines on the page with the start of
-- what they introduce. A run gets ONE reserve, before its first block: separate
-- reserves would let a page end inside the run and strand its upper lines.
function Pandoc(doc)
  local blocks, out = doc.blocks, {}
  local i = 1
  while i <= #blocks do
    local run, n, floor, j = {}, 0, 0, i
    while blocks[j] do
      local lines, reserve = leadin_lines(blocks[j]), reserve_lines(blocks[j])
      -- a sentence or two between a heading and its table or listing goes with them
      if not lines and not reserve and #run > 0 and run[#run].t == "Header"
          and blocks[j].t == "Para" and is_table_or_code(blocks[j + 1]) then
        local text = pandoc.utils.stringify(blocks[j])
        if #text <= 200 then lines = math.ceil(#text / 95) + 1 end
      end
      if lines then
        n = n + lines
        table.insert(run, blocks[j])
      elseif reserve then
        floor = math.max(floor, reserve)
      else
        break
      end
      j = j + 1
    end
    if #run > 0 or (blocks[j] and is_entry_header(blocks[j])) then
      n = n + keep_lines(blocks[j])
    end
    n = math.min(math.max(n, floor), 42)
    if n > 0 then
      table.insert(out, pandoc.RawBlock("latex",
        string.format("\\needspace{%d\\baselineskip}", n)))
      for _, b in ipairs(run) do table.insert(out, b) end
    end
    if blocks[j] then table.insert(out, blocks[j]) end
    i = j + 1
  end
  doc.blocks = out
  return doc
end

-- Check if a paragraph is a syntax definition block
-- Syntax blocks have a VERY specific structure:
--   **MNEMONIC** *operands* **{effects}**
--   **MNEMONIC** *operands* **{effects}**
-- They contain ONLY: Strong, Emph, Space, SoftBreak, LineBreak elements
-- NO top-level Str elements with actual words (prose)
-- Note: Str elements INSIDE Emph are allowed (operand names like Src, Dest)
local function is_syntax_paragraph(content)
  if #content < 1 then
    return false
  end

  -- Must start with Strong (bold mnemonic)
  if content[1].t ~= "Strong" then
    return false
  end

  -- First element must be an uppercase mnemonic
  local first_text = pandoc.utils.stringify(content[1])
  if not (first_text:match("^[A-Z][A-Z0-9_]*$") or
          first_text:match("^[A-Z][A-Z0-9_]*/[A-Z0-9_]+$")) then
    return false
  end

  -- Check TOP-LEVEL elements only - syntax paragraphs should NOT have prose words
  -- They only have: Strong (mnemonic/effects), Emph (operands), Space, SoftBreak, LineBreak
  -- Str elements inside Emph are fine (operand names like Src, Dest, etc.)
  for i, item in ipairs(content) do
    -- Only check top-level Str elements, not those inside Emph/Strong
    if item.t == "Str" then
      local text = item.text
      -- Allow only whitespace, commas, and empty strings
      -- Any actual word content means this is prose
      if text:match("%a%a") then
        -- Two or more consecutive letters = prose word
        return false
      end
    end
  end

  return true
end

-- Process Para elements to add line breaks between multiple syntax forms
-- Pattern: Multiple **MNEMONIC** *operands* **{effects}** on separate lines
-- The PASM2 flag-effect tokens. A bold run built ONLY from these is an effect
-- group, never an instruction mnemonic.
local EFFECT_FLAGS = {
  WC = true, WZ = true, WCZ = true,
  ANDC = true, ANDZ = true,
  ORC  = true, ORZ  = true,
  XORC = true, XORZ = true,
}

-- Is this bold run an instruction mnemonic (and therefore the start of a new
-- syntax form, deserving a line break before it)?
--
-- THE TRAP THIS CLOSES: an effect group written in slash form — WC/WZ,
-- ANDC/ANDZ, ORC/ORZ, XORC/XORZ — is character-for-character the same SHAPE as a
-- dual mnemonic like CALL/RET, so the CAPS/CAPS pattern matched it and a line
-- break was inserted BEFORE THE EFFECTS, splitting one syntax form across two
-- lines. Sixteen lines rendered that way in the Assembly manual (TESTB, TESTBN,
-- TESTP, TESTPN — four forms each). The bare forms (WC, WZ, WCZ, ANDZ, ORZ,
-- XORZ — nine more sites) match the plain-CAPS pattern and carried the same
-- latent bug.
--
-- The old guard was `not text:match("^{")`, which excluded only the BRACE form
-- {WC|WZ|WCZ} — which is why TEST and TESTN, written that way, always rendered
-- correctly while their neighbours did not. Shape-matching cannot separate these
-- cases; membership can. So decide by MEMBERSHIP in EFFECT_FLAGS, and keep the
-- decision in ONE place used by both loops below — the count and the insertion
-- must never disagree about what a mnemonic is.
local function is_mnemonic(text)
  if text == nil or text == "" then return false end
  -- Brace form is an effect group by construction: {WC|WZ|WCZ}
  if text:match("^{") then return false end
  -- A run whose every /- or |-separated part is a flag is an effect group.
  local parts, all_flags = 0, true
  for part in text:gmatch("[^/|]+") do
    parts = parts + 1
    if not EFFECT_FLAGS[part:match("^%s*(.-)%s*$")] then all_flags = false end
  end
  if parts > 0 and all_flags then return false end
  -- Otherwise apply the original mnemonic shapes (ABS, CALL/RET, "MUL / MULS").
  return (text:match("^[A-Z][A-Z0-9_]*$") ~= nil)
      or (text:match("^[A-Z][A-Z0-9_]*/[A-Z0-9_]+$") ~= nil)
      or (text:match("^[A-Z][A-Z0-9_]+ /") ~= nil)
end

-- ONLY operates on syntax definition paragraphs, NOT prose paragraphs
function Para(elem)
  local content = elem.content

  -- Check if this is a syntax definition paragraph (not prose)
  if not is_syntax_paragraph(content) then
    return elem
  end

  -- Count Strong elements that look like instruction mnemonics
  local mnemonic_count = 0
  for i, item in ipairs(content) do
    if item.t == "Strong" then
      -- Mnemonics are ABS, ADDCT1, CALL/RET; effect flags are NOT (see is_mnemonic)
      if is_mnemonic(pandoc.utils.stringify(item)) then
        mnemonic_count = mnemonic_count + 1
      end
    end
  end

  -- If we don't have multiple mnemonics, just return as-is
  if mnemonic_count < 2 then
    return elem
  end

  -- Insert line breaks before each mnemonic (except the first)
  local new_content = {}
  local first_mnemonic_seen = false

  -- Start with syntaxforms environment for tight line spacing
  table.insert(new_content, pandoc.RawInline('latex', '\\begin{syntaxforms}'))

  for i, item in ipairs(content) do
    if item.t == "Strong" then
      -- Same predicate as the count above — they must never disagree
      if is_mnemonic(pandoc.utils.stringify(item)) then
        -- Insert a break before this mnemonic ONLY if the source did not already
        -- put one there.
        --
        -- WHY: this filter exists for syntax forms written on separate source
        -- lines with NO hard break, where pandoc yields a SoftBreak (a space) and
        -- the forms would otherwise run together. But the Assembly source ends
        -- each form with a trailing "\" — a markdown HARD break — which pandoc
        -- already renders as "\\". Adding another produced "\\\\": a BLANK LINE
        -- between every syntax form (F-288). Honor an existing LineBreak; only
        -- supply one when it is missing.
        local prev = (i > 1) and content[i - 1] or nil
        local already_broken = (prev ~= nil) and (prev.t == "LineBreak")
        if first_mnemonic_seen and not already_broken then
          -- Insert a LaTeX line break before this mnemonic
          table.insert(new_content, pandoc.RawInline('latex', '\\\\'))
        end
        first_mnemonic_seen = true
      end
    end

    table.insert(new_content, item)
  end

  -- Close syntaxforms environment
  table.insert(new_content, pandoc.RawInline('latex', '\\end{syntaxforms}'))

  elem.content = new_content
  return elem
end
