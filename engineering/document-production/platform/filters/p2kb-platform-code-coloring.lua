-- P2KB IOSP - Code Coloring Filter (ADAPTED FROM PROVEN SMART PINS)
-- Purpose: ONLY handles code block coloring for div-wrapped blocks
-- No pagination - single responsibility
--
-- Code line width policy: code boxes do NOT wrap (no fancyvrb breaklines). A
-- typeset wrap can't break a comment and re-indent it, nor add a language line
-- continuation, so it produces wrong-looking code AND hides the problem. Over-
-- long code lines are instead an AUTHORSHIP issue: the prepare-manual line-
-- length audit flags any source line exceeding the manual's calibrated column
-- budget K (recorded in its creation-guide.md), and the author shortens it.
--
-- Supported div block types (5-color code system):
--   Spin2 blocks (green):         ::: spin2 (includes configuration)
--   IOSP blocks (yellow):        ::: iosp
--   CORDIC blocks (purple):       ::: cordic (hardware math operations)
--   Multi-COG blocks (blue):      ::: multicog (parallel processing)
--   Antipattern blocks (red):     ::: antipattern
--
-- Prose advisory callouts (set "things to know" apart from running text):
--   Tip blocks (teal):            ::: tip      (helpful shortcut / optimization)
--   Caution blocks (amber):       ::: caution  (hazard / gotcha to avoid)
--
-- Also handles pedagogical elements (legacy; unused in this reference guide):
--   Medicine Cabinet, Your Turn, Sidetrack, etc.
--
-- Version: 1.1 - Integrated mnemonic uppercasing (was separate filter)
-- Date: 2025-11-26
-- Source: Proven Smart Pins workspace filter (3-color -> 5-color expansion)

-- Helper: escape LaTeX specials in a plain-text string.
--
-- THE INVARIANT: any stringify()'d text this filter emits inside a RawBlock MUST
-- pass through here. stringify() flattens an element to plain text, so nothing in
-- the result is intentional LaTeX -- but a raw argument (\addcontentsline{}{}{},
-- a bold title line) bypasses pandoc's escaping entirely. An unescaped & aborts
-- the build; % is worse, silently commenting out the rest of the line with a
-- clean compile log.
--
-- Module-level ON PURPOSE. This lived inside the modecard branch, so the
-- sidetrack handler 100 lines below -- which the modecard comment itself cites as
-- using "the same addcontentsline technique" -- emitted its title unescaped.
-- Per-call-site escaping drifts; one shared helper is why it stops drifting.
local function raw_escape(s)
  s = s:gsub("\\", "\\textbackslash{}")
  s = s:gsub("([%%%$#&_{}])", "\\%1")
  return s
end

-- ===== MNEMONIC UPPERCASING (integrated from p2kb-desilva-mnemonic-bold.lua) =====

-- Complete list of IOSP mnemonics
local mnemonics = {
  "abs", "add", "addct1", "addct2", "addct3", "addpix", "adds", "addsx", "addx",
  "akpin", "alignl", "alignw", "allowi", "altb", "altd", "altgb", "altgn", "altgw",
  "alti", "altr", "alts", "altsb", "altsn", "altsw", "and", "andn", "asmclk",
  "augd", "augs", "bitc", "bith", "bitl", "bitnc", "bitnot", "bitnz", "bitrnd",
  "bitz", "blnpix", "bmask", "brk", "byte", "call", "calla", "callb", "calld",
  "callpa", "callpb", "cmp", "cmpm", "cmpr", "cmps", "cmpsub", "cmpsx", "cmpx",
  "cogatn", "cogbrk", "cogexec", "cogid", "coginit", "cogstop", "crcbit", "crcnib",
  "debug", "decmod", "decod", "dirc", "dirh", "dirl", "dirnc", "dirnot", "dirnz",
  "dirrnd", "dirz", "djf", "djnf", "djnz", "djz", "drvc", "drvh", "drvl", "drvnc",
  "drvnot", "drvnz", "drvrnd", "drvz", "encod", "execf", "fblock", "fge", "fges",
  "fit", "fle", "fles", "fltc", "flth", "fltl", "fltnc", "fltnot", "fltnz",
  "fltrnd", "fltz", "getbrk", "getbyte", "getct", "getnib", "getmull", "getmulh",
  "getptr", "getqx", "getqy", "getrnd", "getscp", "getword", "getxacc", "hubexec",
  "hubset", "ijnz", "ijz", "incmod", "jatn", "jct1", "jct2", "jct3", "jfbw",
  "jint", "jmp", "jmprel", "jnatn", "jnct1", "jnct2", "jnct3", "jnfbw", "jnint",
  "jnpat", "jnqmt", "jnse1", "jnse2", "jnse3", "jnse4", "jnxfi", "jnxmt", "jnxrl",
  "jnxro", "jpat", "jqmt", "jse1", "jse2", "jse3", "jse4", "jxfi", "jxmt", "jxrl",
  "jxro", "loc", "locknew", "lockrel", "lockret", "locktry", "long", "mergeb",
  "mergew", "mixpix", "modc", "modcz", "modz", "mov", "movbyts", "mul", "mulpix",
  "muls", "muxc", "muxnc", "muxnibs", "muxnits", "muxnz", "muxq", "muxz", "neg",
  "negc", "negnc", "negnz", "negx", "negz", "nixint1", "nixint2", "nixint3", "nop",
  "not", "ones", "or", "org", "orgh", "outc", "outh", "outl", "outnc", "outnot",
  "outnz", "outrnd", "outz", "pollatn", "pollct1", "pollct2", "pollct3", "pollfbw",
  "pollint", "pollpat", "pollqmt", "pollse1", "pollse2", "pollse3", "pollse4",
  "pollxfi", "pollxmt", "pollxrl", "pollxro", "pop", "popa", "popb", "posx", "push",
  "pusha", "pushb", "qdiv", "qexp", "qfrac", "qlog", "qmul", "qrotate", "qsqrt",
  "qvector", "rcl", "rcr", "rczl", "rczr", "rdbyte", "rdfast", "rdlong", "rdlut",
  "rdluts", "rdpin", "rdword", "rep", "res", "resi0", "resi1", "resi2", "resi3", "ret", "reta",
  "retb", "reti0", "reti1", "reti2", "reti3", "rev", "rfbyte", "rflong", "rfvar",
  "rfvars", "rfword", "rgbexp", "rgbsqz", "rol", "rolbyte", "rolnib", "rolword",
  "ror", "rqpin", "sal", "sar", "sca", "scas", "scl", "setbyte", "setcfrq", "setci",
  "setcmod", "setcq", "setcy", "setd", "setdacs", "setint1", "setint2", "setint3",
  "setluts", "setnib", "setpat", "setpiv", "setpix", "setq", "setq2", "setr",
  "sets", "setscp", "setse1", "setse2", "setse3", "setse4", "setword", "setxfrq",
  "seussf", "seussr", "shl", "shr", "signx", "skip", "skipf", "splitb", "splitw",
  "stalli", "sub", "subr", "subs", "subsx", "subx", "sumc", "sumnc", "sumnz",
  "sumz", "test", "testb", "testbn", "testn", "testp", "testpn", "tjf", "tjnf",
  "tjns", "tjnz", "tjs", "tjv", "tjz", "trgint1", "trgint2", "trgint3",
  "waitatn", "waitcnt", "waitct1", "waitct2", "waitct3", "waitfbw", "waitint",
  "waitpat", "waitpeq", "waitpne", "waitse1", "waitse2", "waitse3", "waitse4", "waitx",
  "waitxfi", "waitxmt", "waitxrl", "waitxro", "wfbyte", "wflong", "wfword",
  "wmlong", "word", "wrbyte", "wrc", "wrfast", "wrlong", "wrlut", "wrnc", "wrnz",
  "wrpin", "wrword", "wrz", "wxpin", "wypin", "xcont", "xinit", "xor", "xoro32",
  "xstop", "xzero", "zerox"
}

-- Build lookup table for fast matching
local mnemonic_set = {}
for _, m in ipairs(mnemonics) do
  mnemonic_set[m:lower()] = true
end

-- Check if a word is a mnemonic
local function is_mnemonic(word)
  return mnemonic_set[word:lower()] ~= nil
end

-- ===== GLYPH SUBSTITUTION (mono-font coverage) =====
-- IBM Plex Mono lacks GREEK CAPITAL OMEGA (U+03A9) but DOES carry the
-- canonically-equivalent OHM SIGN (U+2126), which is visually identical.
-- Ω in code comments (e.g. resistor values like "15kΩ") is authored as U+03A9
-- and would render as a missing-glyph box inside a mono code block. Remap it to
-- U+2126 at render time so the ohm symbol prints; the markdown source is left
-- untouched. Prose (Plex Sans) carries both codepoints, so this is mono-only.
-- (Verified on the Forge via the ohm-probe round-trip, doc-style-change sprint.)
-- Bytes: U+03A9 = CE A9, U+2126 = E2 84 A6 (both literal, no Lua pattern magic).
local function ohm_fix(text)
  return (text:gsub("\xCE\xA9", "\xE2\x84\xA6"))
end

-- ===== EXAMPLE-LIBRARY FILENAME CAPTION =====
-- A *worked example* (a complete, runnable program — not a snippet) is tagged in
-- the markdown with a filename caption attribute, e.g.
--   ```{.spin2 caption="ch05-plot-gauge.spin2"}
-- The caption attribute is the SINGLE SOURCE OF TRUTH for the example library:
--   (a) here it prints a small, quiet filename inside the bottom of the code box so
--       a reader can find that exact program in the manual's example-library ZIP, and
--   (b) build-example-library.py extracts every caption-tagged block to a file of
--       that name and zips them — so the shipped file is, verbatim, the printed block.
-- Bare code blocks (no caption attribute) are snippets: no caption, not extracted.
-- Returns '' when there is no caption, so un-curated manuals show nothing (no gate flag).
local function example_caption(attribs)
  local cap = attribs and attribs.caption
  if not cap or cap == '' then return '' end
  cap = cap:gsub('\\', '\\textbackslash{}')
  cap = cap:gsub('([%%%$#&_{}])', '\\%1')
  return '{\\par\\nopagebreak\\vspace{3pt}\\hfill\\footnotesize\\ttfamily\\color{black!50}'
         .. cap .. '}\n'
end

-- Uppercase mnemonics in a single line of code (stops at comment)
local function uppercase_mnemonics_in_line(line)
  -- Find comment start (single quote in IOSP)
  local comment_start = line:find("'")
  local code_part = comment_start and line:sub(1, comment_start - 1) or line
  local comment_part = comment_start and line:sub(comment_start) or ""

  -- Process only the code part
  local result = {}
  local i = 1
  local len = #code_part

  while i <= len do
    local char = code_part:sub(i, i)

    -- Match words starting with letter, can contain digits (for addct1, waitct2, setse1, etc.)
    if char:match("%a") then
      local word_start = i
      while i <= len and code_part:sub(i, i):match("[%a%d]") do
        i = i + 1
      end
      local word = code_part:sub(word_start, i - 1)

      local char_before = word_start > 1 and code_part:sub(word_start - 1, word_start - 1) or ""
      local char_after = i <= len and code_part:sub(i, i) or ""

      local is_part_of_identifier = char_before:match("[%w_]") or char_after:match("[%w_]")

      if is_mnemonic(word) and not is_part_of_identifier then
        table.insert(result, word:upper())
      else
        table.insert(result, word)
      end
    else
      table.insert(result, char)
      i = i + 1
    end
  end

  return table.concat(result) .. comment_part
end

-- Uppercase mnemonics in code text (process line by line)
local function uppercase_mnemonics(text)
  local lines = {}
  for line in text:gmatch("([^\n]*)\n?") do
    table.insert(lines, uppercase_mnemonics_in_line(line))
  end
  -- Remove trailing empty line if original didn't have one
  if #lines > 0 and lines[#lines] == "" and not text:match("\n$") then
    table.remove(lines)
  end
  -- Mono code path: fix ohm glyph (Plex Mono lacks U+03A9) before typesetting.
  return ohm_fix(table.concat(lines, "\n"))
end

-- ===== DIV HANDLER =====

-- Handle Div elements for code blocks and pedagogical elements
function Div(div)
  local classes = div.classes
  
  -- ===== CODE BLOCK DIVS (5-color code system) =====
  
  -- Antipattern blocks: ::: antipattern -> AntipatternBlock environment (RED)
  if classes:includes("antipattern") then
    -- Find the CodeBlock inside this div
    local code_block = nil
    pandoc.walk_block(div, {
      CodeBlock = function(cb)
        code_block = cb
        return cb
      end
    })

    if code_block then
      -- Uppercase mnemonics in the code text
      local processed_text = uppercase_mnemonics(code_block.text)
      -- Return complete LaTeX block for antipattern styling
      local latex_block = '\\begin{AntipatternBlock}\n' ..
                         '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                         processed_text .. '\n' ..
                         '\\end{Verbatim}\n' ..
                         '\\end{AntipatternBlock}'
      return pandoc.RawBlock('latex', latex_block)
    end
  
  -- Spin2 blocks: ::: spin2 -> Spin2Block environment (GREEN)
  -- Note: This includes configuration blocks (WRPIN:/WXPIN:/WYPIN:) per pedagogical decision
  elseif classes:includes("spin2") then
    -- Find the CodeBlock inside this div
    local code_block = nil
    pandoc.walk_block(div, {
      CodeBlock = function(cb)
        code_block = cb
        return cb
      end
    })
    
    if code_block then
      -- Return complete LaTeX block for Spin2 styling
      local latex_block = '\\begin{Spin2Block}\n' ..
                         '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                         ohm_fix(code_block.text) .. '\n' ..
                         '\\end{Verbatim}\n' ..
                         '\\end{Spin2Block}'
      return pandoc.RawBlock('latex', latex_block)
    end
    
  -- IOSP blocks: ::: iosp -> IOSPBlock environment (YELLOW)
  elseif classes:includes("iosp") then
    -- Find the CodeBlock inside this div
    local code_block = nil
    pandoc.walk_block(div, {
      CodeBlock = function(cb)
        code_block = cb
        return cb
      end
    })

    if code_block then
      -- Uppercase mnemonics in the code text
      local processed_text = uppercase_mnemonics(code_block.text)
      -- Return complete LaTeX block using Verbatim
      local latex_block = '\\begin{IOSPBlock}\n' ..
                         '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                         processed_text .. '\n' ..
                         '\\end{Verbatim}\n' ..
                         '\\end{IOSPBlock}'
      return pandoc.RawBlock('latex', latex_block)
    end
    
  -- CORDIC blocks: ::: cordic -> CORDICBlock environment (PURPLE)
  elseif classes:includes("cordic") then
    -- Find the CodeBlock inside this div
    local code_block = nil
    pandoc.walk_block(div, {
      CodeBlock = function(cb)
        code_block = cb
        return cb
      end
    })

    if code_block then
      -- Uppercase mnemonics in the code text
      local processed_text = uppercase_mnemonics(code_block.text)
      -- Return complete LaTeX block for CORDIC styling
      local latex_block = '\\begin{CORDICBlock}\n' ..
                         '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                         processed_text .. '\n' ..
                         '\\end{Verbatim}\n' ..
                         '\\end{CORDICBlock}'
      return pandoc.RawBlock('latex', latex_block)
    end

  -- Multi-COG blocks: ::: multicog -> MultiCOGBlock environment (BLUE)
  elseif classes:includes("multicog") then
    -- Find the CodeBlock inside this div
    local code_block = nil
    pandoc.walk_block(div, {
      CodeBlock = function(cb)
        code_block = cb
        return cb
      end
    })

    if code_block then
      -- Uppercase mnemonics in the code text
      local processed_text = uppercase_mnemonics(code_block.text)
      -- Return complete LaTeX block for Multi-COG styling
      local latex_block = '\\begin{MultiCOGBlock}\n' ..
                         '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                         processed_text .. '\n' ..
                         '\\end{Verbatim}\n' ..
                         '\\end{MultiCOGBlock}'
      return pandoc.RawBlock('latex', latex_block)
    end
  
  -- ===== MODE REFERENCE CARDS (Appendix F) =====
  -- ::: modecard wraps a mode's title (a Header), one-line brief, and short
  -- description in a red left-bar ModeBlock. The Header is rendered as a bold
  -- title line INSIDE the bar (not as a section), with a manual TOC entry so the
  -- mode still appears in the table of contents and PDF bookmarks (same
  -- addcontentsline technique as the sidetrack handler below). Special LaTeX
  -- characters in the title (%, _, & ...) are re-escaped via the module-level
  -- raw_escape() because the title text, once parsed by Pandoc, is emitted into a
  -- raw-LaTeX block.
  elseif classes:includes("modecard") then
    local esc = raw_escape
    local title = nil
    local body = {}
    for _, block in ipairs(div.content) do
      if not title and block.t == "Header" then
        title = pandoc.utils.stringify(block.content)
      else
        table.insert(body, block)
      end
    end
    local result = {}
    -- Each mode starts on its own page (confirmed preference). \clearpage gives
    -- every mode a full page for its card + register usage + example + reference,
    -- which is what naturally happened for the longer late modes and is now
    -- applied uniformly to all of them.
    table.insert(result, pandoc.RawBlock('latex', '\\clearpage'))
    table.insert(result, pandoc.RawBlock('latex', '\\begin{ModeBlock}'))
    if title then
      table.insert(result, pandoc.RawBlock('latex',
        '\\phantomsection\\addcontentsline{toc}{section}{' .. esc(title) .. '}'))
      table.insert(result, pandoc.RawBlock('latex',
        '{\\large\\bfseries ' .. esc(title) .. '}\\par\\vspace{3pt}'))
    end
    for _, block in ipairs(body) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{ModeBlock}'))
    return result

  -- ===== ADVISORY CALLOUTS (prose) =====
  -- ::: tip      -> TipBlock      (teal, helpful shortcut / optimization)
  -- ::: caution  -> CautionBlock  (amber, hazard / gotcha to avoid)
  -- ::: hardware -> HardwareBlock (graphite, silicon-level detail affecting usage)
  -- All wrap PROSE content (rendered normally by Pandoc) between the box
  -- begin/end; the TIP / CAUTION / HARDWARE title bar comes from the box
  -- definition in p2kb-platform-content.sty, so nothing is injected here.
  -- Platform standard.
  elseif classes:includes("tip") then
    local result = {pandoc.RawBlock('latex', '\\begin{TipBlock}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{TipBlock}'))
    return result

  elseif classes:includes("caution") then
    local result = {pandoc.RawBlock('latex', '\\begin{CautionBlock}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{CautionBlock}'))
    return result

  elseif classes:includes("hardware") then
    local result = {pandoc.RawBlock('latex', '\\begin{HardwareBlock}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{HardwareBlock}'))
    return result

  -- ===== TOOL-DEVELOPER REVIEW (draft scaffolding, never published) =====
  -- ::: {.tool-review who="Eric Smith — FlexSpin"} -> ToolReviewBlock
  -- A question put to a named outside tool author in a review draft. The `who`
  -- attribute becomes the box title, so a reviewer can find their own questions
  -- in a long PDF. Every one of these is meant to be answered and deleted before
  -- publication; the release gate fails if one survives (see the .sty comment).
  -- `who` is escaped: these titles carry real names and em-dashes, and an
  -- unescaped & or _ in a macro argument would abort the build.
  elseif classes:includes("tool-review") then
    local who = div.attributes["who"] or "unattributed"
    who = who:gsub("\\", "\\textbackslash{}"):gsub("([&%%%$#_{}])", "\\%1")
    local result = {pandoc.RawBlock('latex',
      '\\begin{ToolReviewBlock}{' .. who .. '}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{ToolReviewBlock}'))
    return result

  -- ===== DESILVA PEDAGOGICAL ELEMENTS =====

  elseif classes:includes("medicine-cabinet") then
    local result = {pandoc.RawBlock('latex', '\\begin{dsmedicinecabinet}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dsmedicinecabinet}'))
    return result

  elseif classes:includes("your-turn") then
    local result = {pandoc.RawBlock('latex', '\\begin{dsyourturn}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dsyourturn}'))
    return result

  elseif classes:includes("sidetrack") then
    -- Extract title from first heading in sidetrack for TOC entry
    local sidetrack_title = nil
    for _, block in ipairs(div.content) do
      if block.t == "Header" then
        sidetrack_title = pandoc.utils.stringify(block.content)
        break
      end
    end

    local result = {pandoc.RawBlock('latex', '\\begin{dssidetrack}')}
    -- Add TOC entry if we found a title
    if sidetrack_title then
      table.insert(result, pandoc.RawBlock('latex',
        '\\addcontentsline{toc}{section}{Sidetrack: ' .. raw_escape(sidetrack_title) .. '}'))
    end
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dssidetrack}'))
    return result

  elseif classes:includes("uff") then
    local result = {pandoc.RawBlock('latex', '\\begin{dsuff}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dsuff}'))
    return result

  elseif classes:includes("well") then
    local result = {pandoc.RawBlock('latex', '\\begin{dswell}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dswell}'))
    return result

  elseif classes:includes("have-fun") then
    local result = {pandoc.RawBlock('latex', '\\begin{dshavefun}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dshavefun}'))
    return result

  elseif classes:includes("interlude") then
    local result = {pandoc.RawBlock('latex', '\\begin{InterludeBlock}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{InterludeBlock}'))
    return result

  elseif classes:includes("chapterend") then
    local result = {pandoc.RawBlock('latex', '\\begin{dschapterend}')}
    for _, block in ipairs(div.content) do
      table.insert(result, block)
    end
    table.insert(result, pandoc.RawBlock('latex', '\\end{dschapterend}'))
    return result
  end

  -- Return div unchanged if not a recognized type
  return div
end

-- NO Header function - pagination is handled by separate filter

-- CodeBlock function - handles code blocks with language classes that appear
-- inside other elements (like sidetracks) where they aren't in a div wrapper
function CodeBlock(cb)
  local classes = cb.classes

  -- Check for iosp or pasm language tag
  if classes:includes("iosp") or classes:includes("pasm") or classes:includes("pasm2") then
    local processed_text = uppercase_mnemonics(cb.text)
    local latex_block = '\\begin{IOSPBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                       processed_text .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       example_caption(cb.attributes) ..
                       '\\end{IOSPBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Check for spin2 language tag
  elseif classes:includes("spin2") then
    local latex_block = '\\begin{Spin2Block}\n' ..
                       '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                       ohm_fix(cb.text) .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       example_caption(cb.attributes) ..
                       '\\end{Spin2Block}'
    return pandoc.RawBlock('latex', latex_block)

  -- Check for cordic language tag
  elseif classes:includes("cordic") then
    local processed_text = uppercase_mnemonics(cb.text)
    local latex_block = '\\begin{CORDICBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                       processed_text .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       example_caption(cb.attributes) ..
                       '\\end{CORDICBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Check for multicog language tag
  elseif classes:includes("multicog") then
    local processed_text = uppercase_mnemonics(cb.text)
    local latex_block = '\\begin{MultiCOGBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                       processed_text .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       example_caption(cb.attributes) ..
                       '\\end{MultiCOGBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Antipattern code: ```antipattern -> AntipatternBlock (red). "What NOT to do."
  -- Mnemonics uppercased like the other code colors. The DeSilva tutorial authors
  -- any "wrong way" caption as prose ABOVE this fence (not inside).
  elseif classes:includes("antipattern") then
    local processed_text = uppercase_mnemonics(cb.text)
    local latex_block = '\\begin{AntipatternBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=-10pt]\n' ..
                       processed_text .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       '\\end{AntipatternBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Instruction syntax forms: ```syntax -> SyntaxBlock (slate, reference tier).
  -- No line-number gutter (numbers removed platform-wide). Content is shown
  -- verbatim (KB-sourced, already uppercased).
  elseif classes:includes("spin-syntax") or classes:includes("syntax")
         or classes:includes("pasm-syntax") or classes:includes("debug-syntax")
         or classes:includes("debug-config") or classes:includes("debug-update") then
    local txt = cb.text:gsub("%s+$", "")
    -- Bar color + enclosed title encode the syntax dialect / DEBUG-directive phase.
    -- The title is a SMALL, quiet bold tag (\footnotesize) so the directive itself
    -- stays the prominent thing, not its label:
    --   spin-syntax                  -> blue,  "Spin2 Syntax"
    --   debug-config                 -> blue,  "Configuration Directive" (DEBUG
    --                                   window Configuration phase, XXX_Configure:
    --                                   creation-line setup directives)
    --   debug-update / debug-syntax  -> blue,  "Update Directive" (DEBUG window
    --                                   Update phase, XXX_Update: directives sent
    --                                   after creation, incl. data feeds + CLEAR/SAVE)
    --   syntax / pasm-syntax         -> green, "PASM2 Syntax"
    local barcolor, title
    if classes:includes("spin-syntax") then
      barcolor, title = 'iosp-spin2-border', 'Spin2 Syntax'
    elseif classes:includes("debug-config") then
      barcolor, title = 'iosp-spin2-border', 'Configuration Directive'
    elseif classes:includes("debug-update") or classes:includes("debug-syntax") then
      barcolor, title = 'iosp-spin2-border', 'Update Directive'
    else
      barcolor, title = 'iosp-pasm2-border', 'PASM2 Syntax'
    end
    -- Syntax forms read cleaner without a line-number gutter (numbers removed
    -- platform-wide; blocks now continue across pages so the gutter is no longer
    -- needed as a continuity cue).
    local verb = '\\begin{Verbatim}\n'
    local latex_block = '\\begin{SyntaxBlock}{' .. barcolor .. '}\n' ..
                       '{\\footnotesize\\bfseries\\color{' .. barcolor .. '}' .. title .. '}\\par\\vspace{2pt}\n' ..
                       verb ..
                       txt .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       '\\end{SyntaxBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Bit-field / register-layout diagrams: ```layout -> LayoutBlock (bronze). No numbers.
  elseif classes:includes("layout") then
    local txt = cb.text:gsub("%s+$", "")
    local latex_block = '\\begin{LayoutBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=0pt]\n' ..
                       txt .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       '\\end{LayoutBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Formulas / worked calculations: ```formula -> FormulaBlock (indigo). No numbers.
  elseif classes:includes("formula") then
    local txt = cb.text:gsub("%s+$", "")
    local latex_block = '\\begin{FormulaBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=0pt]\n' ..
                       txt .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       '\\end{FormulaBlock}'
    return pandoc.RawBlock('latex', latex_block)

  -- Terminal commands: ```command (or console/terminal/shell) -> CommandBlock.
  -- A command typed at the OS terminal, NOT P2 source: no line numbers, no prompt
  -- prefix (cross-platform). Styled distinctly so it never reads as code.
  elseif classes:includes("command") or classes:includes("console")
         or classes:includes("terminal") or classes:includes("shell") then
    local txt = cb.text:gsub("%s+$", "")
    local latex_block = '\\begin{CommandBlock}\n' ..
                       '\\begin{Verbatim}[xleftmargin=0pt]\n' ..
                       txt .. '\n' ..
                       '\\end{Verbatim}\n' ..
                       '\\end{CommandBlock}'
    return pandoc.RawBlock('latex', latex_block)
  end

  -- Return unchanged if not a recognized language
  return cb
end

-- ===== LISTINGS INSIDE A LIST ITEM =====

-- Pandoc indents everything in a list item by two spaces when it writes LaTeX, and
-- Verbatim prints them. "gobble" drops them again: two for each list around the listing.
local function drop_item_indent(list)
  return pandoc.walk_block(list, {
    RawBlock = function(rb)
      if rb.format ~= "latex" or not rb.text:find("\\begin{Verbatim}", 1, true) then
        return nil
      end
      local text = rb.text:gsub("\\begin{Verbatim}(%[?)([^\n]*)", function(open, rest)
        if open == "" then return "\\begin{Verbatim}[gobble=2]" .. rest end
        local depth, others = rest:match("^gobble=(%d+),(.*)$")
        if not depth then
          depth, others = rest:match("^gobble=(%d+)(%].*)$")
          if depth then return "\\begin{Verbatim}[gobble=" .. (tonumber(depth) + 2) .. others end
          return "\\begin{Verbatim}[gobble=2," .. rest
        end
        return "\\begin{Verbatim}[gobble=" .. (tonumber(depth) + 2) .. "," .. others
      end)
      return pandoc.RawBlock("latex", text)
    end
  })
end

function BulletList(list) return drop_item_indent(list) end
function OrderedList(list) return drop_item_indent(list) end