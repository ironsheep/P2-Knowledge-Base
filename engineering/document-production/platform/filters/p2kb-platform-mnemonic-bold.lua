-- P2KB Mnemonic Uppercase Filter (filename kept as -bold for stability)
-- Renders IOSP mnemonics as UPPERCASE in prose and code
-- Version: 3.0 - Prose mnemonics are UPPERCASE, NOT bold
--
-- Rationale (policy decision 2026-06-29): uppercase carries the mnemonic's
-- identity and matches its appearance in code, so a prose mention and a code
-- occurrence read as the SAME token — one identity for the reader to learn.
-- Bold is reserved for genuine emphasis; spending it on every mnemonic dilutes
-- that signal and fragments narrative reading (the "ransom-note" effect). This
-- also dissolves the old bold-path inconsistency where mnemonics adjacent to
-- punctuation ("(ALTS", "RDFAST/WRFAST") bolded unevenly. See the Platform
-- Freshness Ledger in PUBLICATION-ROSTER.md.
--
-- Behavior:
-- - In code blocks: uppercase all mnemonics
-- - In inline code: uppercase all mnemonics
-- - In narrative prose: UPPERCASE mnemonics (grammar-aware, to avoid false
--   positives on common English words: and, or, not, etc.) — NO bold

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
  "pollxfi", "pollxmt", "pollxrl", "pollxro", "pop", "popa", "popb", "posx",
  "push", "pusha", "pushb", "qdiv", "qexp", "qfrac", "qlog", "qmul", "qrotate",
  "qsqrt", "qvector", "rcl", "rcr", "rczl", "rczr", "rdbyte", "rdfast", "rdlong",
  "rdlut", "rdluts", "rdpin", "rdword", "rep", "res", "resi0", "resi1", "resi2",
  "resi3", "ret", "reta", "retb", "reti0", "reti1", "reti2", "reti3", "rev",
  "rfbyte", "rflong", "rfvar", "rfvars", "rfword", "rgbexp", "rgbsqz", "rol",
  "rolbyte", "rolnib", "rolword", "ror", "rqpin", "sal", "sar", "sca", "scas",
  "scl", "setbyte", "setcfrq", "setci", "setcmod", "setcq", "setcy", "setd",
  "setdacs", "setint1", "setint2", "setint3", "setluts", "setnib", "setpat",
  "setpiv", "setpix", "setq", "setq2", "setr", "sets", "setscp", "setse1",
  "setse2", "setse3", "setse4", "setword", "setxfrq", "seussf", "seussr", "shl",
  "shr", "signx", "skip", "skipf", "splitb", "splitw", "stalli", "sub", "subr",
  "subs", "subsx", "subx", "sumc", "sumnc", "sumnz", "sumz", "test", "testb",
  "testbn", "testn", "testp", "testpn", "tjf", "tjnf", "tjns", "tjnz", "tjs",
  "tjv", "tjz", "trgint1", "trgint2", "trgint3", "waitatn", "waitcnt", "waitct1",
  "waitct2", "waitct3", "waitfbw", "waitint", "waitpat", "waitpeq", "waitpne",
  "waitse1", "waitse2", "waitse3", "waitse4", "waitx", "waitxfi", "waitxmt",
  "waitxrl", "waitxro", "wfbyte", "wflong", "wfword", "wmlong", "word", "wrbyte",
  "wrc", "wrfast", "wrlong", "wrlut", "wrnc", "wrnz", "wrpin", "wrword", "wrz",
  "wxpin", "wypin", "xcont", "xinit", "xor", "xoro32", "xstop", "xzero", "zerox"
}

-- Build lookup table for fast matching
local mnemonic_set = {}
for _, m in ipairs(mnemonics) do
  mnemonic_set[m:lower()] = true
end

-- Words that are commonly used as English and need grammar checking
-- These require context analysis to determine if they're instructions
local ambiguous_words = {
  ["and"] = true,
  ["or"] = true,
  ["not"] = true,
  ["long"] = true,
  ["word"] = true,
  ["byte"] = true,
  ["add"] = true,
  ["adds"] = true,
  ["test"] = true,
  ["call"] = true,
  ["fit"] = true,
  ["push"] = true,
  ["pop"] = true,
  ["ret"] = true,
  ["rep"] = true,
  ["sub"] = true,
  ["neg"] = true,
  ["abs"] = true,
  ["rev"] = true,
  ["ones"] = true,
  ["skip"] = true,
  ["debug"] = true,
  ["sets"] = true,  -- "sets direction" vs SETS instruction
}

-- Check if a word is a mnemonic
local function is_mnemonic(word)
  return mnemonic_set[word:lower()] ~= nil
end

-- Check if word is ambiguous (common English word)
local function is_ambiguous(word)
  return ambiguous_words[word:lower()] ~= nil
end

-- Words that point at a name: "the OR instruction", "an AND operation". Without one
-- of these in front, "data or instruction" is a conjunction.
local naming_words = {
  ["the"] = true, ["a"] = true, ["an"] = true, ["this"] = true, ["that"] = true,
  ["each"] = true, ["every"] = true,
}

-- Grammar patterns that indicate English usage (NOT an instruction)
-- prev_word is the word before, next_word is the word after
-- suffix is any trailing characters after the word (like "-level" in "BYTE-level")
local function is_english_context(word, prev_word, next_word, suffix)
  local w = word:lower()
  local prev = prev_word and prev_word:lower() or ""
  local next = next_word and next_word:lower() or ""
  local suf = suffix and suffix:lower() or ""

  -- Check for hyphenated compounds - if suffix starts with hyphen, check what follows
  -- e.g., "BYTE-level" has suffix "-level"
  if suf:match("^%-") then
    local hyphen_word = suf:match("^%-(%a+)")
    if hyphen_word then
      -- Treat hyphenated compound as English usage
      -- "BYTE-level", "WORD-aligned", etc.
      return true
    end
  end

  -- "and" as conjunction: "X and Y", "and the", "and then", "and also"
  if w == "and" then
    -- "the and instruction" names it; "code and instruction" does not
    if naming_words[prev] and (next == "instruction" or next == "performs") then
      return false
    end
    -- "configuration AND operation" - AND as conjunction
    if next == "operation" or next == "operations" then
      return true
    end
    -- Otherwise, "and" in prose is almost always a conjunction
    -- The instruction AND is typically written as `AND` in code or "the AND instruction"
    return true
  end

  -- "or" as conjunction: "X or Y", "either...or", "or the"
  if w == "or" then
    -- "the or instruction" names it; "data or instruction" does not
    if naming_words[prev] and
       (next == "instruction" or next == "performs" or next == "operation") then
      return false
    end
    -- Otherwise, "or" in prose is almost always a conjunction
    -- The instruction OR is typically written as `OR` in code or "the OR instruction"
    return true
  end

  -- "not" as negation: "not the", "does not", "is not", "will not", "do not", "can not"
  if w == "not" then
    -- "the not instruction" names it; "hub slot, not instruction fetch" does not
    if naming_words[prev] and
       (next == "instruction" or next == "performs" or next == "operation") then
      return false
    end
    -- Otherwise, "not" in prose is almost always negation
    -- The instruction NOT is typically written as `NOT` in code or "the NOT instruction"
    return true
  end

  -- "long" as adjective: "long time", "long value", "how long", "too long"
  if w == "long" then
    if prev == "how" or prev == "too" or prev == "very" or prev == "a" or
       prev == "the" then
      return true
    end
    if next == "time" or next == "value" or next == "values" or next == "enough" or
       next == "way" or next == "period" or next == "run" then
      return true
    end
    if next == "instruction" or next == "directive" then
      return false
    end
    -- Default: "long" in prose is the adjective/noun (long time, a long, etc.)
    return true
  end

  -- "word" as noun: "the word", "a word", "word value"
  if w == "word" then
    if prev == "the" or prev == "a" or prev == "each" or prev == "every" or
       prev == "this" or prev == "that" then
      return true
    end
    if next == "value" or next == "values" or next == "size" or next == "aligned" then
      return true
    end
    if next == "instruction" or next == "directive" then
      return false
    end
    -- Default: "word" in prose is the noun (a word, the word, word value)
    return true
  end

  -- "byte" as noun/adjective: "the byte", "a byte", "byte value", "BYTE-level"
  if w == "byte" then
    if prev == "the" or prev == "a" or prev == "each" or prev == "every" or
       prev == "per" or prev == "one" then
      return true
    end
    if next == "value" or next == "values" or next == "size" or next == "aligned" or
       next == "boundary" or next == "order" or next == "level" then
      return true
    end
    -- Hyphenated compounds: "BYTE-level", "BYTE-sized" etc.
    -- The next "word" after hyphen stripping might be "level"
    if next and next:match("^level") then
      return true
    end
    if next == "instruction" or next == "directive" then
      return false
    end
    -- Default: "byte" in prose is the noun/adjective (a byte, byte order, style byte)
    return true
  end

  -- "add" as verb: "add to", "add the", "to add", "will add"
  if w == "add" then
    -- If followed by instruction/directive keywords, it's the instruction
    if next == "instruction" or next == "performs" or next == "operation" then
      return false
    end
    -- Otherwise, "add" in prose is almost always the verb
    -- The instruction ADD is typically written as `ADD` in code or "the ADD instruction"
    return true
  end

  -- "adds" as verb: "adds two", "adds the", "X adds Y" (mirrors "add")
  if w == "adds" then
    if next == "instruction" or next == "performs" or next == "operation" then
      return false
    end
    return true
  end

  -- "sub" as prefix/noun: rarely used alone in English, usually instruction
  if w == "sub" then
    -- Almost always the instruction in this context
    return false
  end

  -- "test" as verb: "test the", "to test", "will test"
  if w == "test" then
    if next == "instruction" or next == "performs" or next == "bits" then
      return false
    end
    if prev == "to" or prev == "will" or prev == "can" or prev == "could" or
       prev == "would" or prev == "should" or prev == "must" or prev == "the" or
       prev == "a" or prev == "up" or prev == "unit" or prev == "each" or
       prev == "one" or prev == "first" or prev == "smoke" or prev == "self" or
       prev == "quick" or prev == "every" or prev == "manual" then
      return true
    end
    if next == "the" or next == "a" or next == "an" or next == "this" or
       next == "that" or next == "it" or next == "whether" or next == "if" or
       next == "for" or next == "per" or next == "case" or next == "cases" or
       next == "suite" or next == "fails" or next == "passes" or next == "harness" or
       next == "rig" or next == "bench" or next == "first" then
      return true
    end
    -- Default: bare prose "test" is the common English noun/verb ("the intuitive
    -- test", "that test is tidy"); a genuine TEST-instruction reference is written
    -- in code (`TEST`) or as "the TEST instruction", both caught above.
    return true
  end

  -- "call" as verb: "call the", "to call", "will call"
  if w == "call" then
    if next == "instruction" or next == "performs" then
      return false
    end
    if prev == "to" or prev == "will" or prev == "can" or prev == "could" or
       prev == "would" or prev == "should" or prev == "must" or prev == "a" or
       prev == "the" or prev == "function" or prev == "subroutine" or
       prev == "drivers" or prev == "driver" or prev == "they" or prev == "we" or
       prev == "you" or prev == "code" or prev == "method" or prev == "methods" or
       prev == "object" or prev == "objects" or prev == "caller" or prev == "callers" or
       prev == "which" or prev == "that" then
      return true
    end
    -- A counted noun: "each call", "one call", "per call", "a single call". These
    -- printed as "single CALL" / "one CALL" in the I/O and Smart Pins guide and as
    -- "each CALL" in P2 Errata v0.3.0's draft. "each CALL instruction" stays the
    -- instruction: the `next == "instruction"` test above runs first.
    if prev == "each" or prev == "one" or prev == "per" or prev == "every" or
       prev == "single" or prev == "first" or prev == "last" or prev == "next" then
      return true
    end
    if next == "the" or next == "a" or next == "an" or next == "this" or
       next == "that" or next == "it" or next == "to" or next == "into" or
       next == "on" or next == "onto" or next == "for" or next == "out" or
       next == "upon" or next == "back" or next == "them" or next == "these" or
       next == "those" or next == "when" or next == "whenever" then
      return true
    end
    -- Default: "call" in prose is the common noun/verb ("call depth", "call stack",
    -- "jump and call instructions"); the CALL instruction is written `CALL`, CALL,
    -- or "the call instruction", caught above.
    return true
  end

  -- "fit" as verb: "fit in", "to fit", "will fit", "does fit", "you fit"
  if w == "fit" then
    if prev == "to" or prev == "will" or prev == "can" or prev == "could" or
       prev == "would" or prev == "should" or prev == "must" or prev == "does" or
       prev == "do" or prev == "did" or prev == "doesn" or
       prev == "you" or prev == "we" or prev == "they" or prev == "i" then
      return true
    end
    if next == "in" or next == "into" or next == "within" or next == "the" or
       next == "a" or next == "an" then
      return true
    end
    if next == "directive" or next == "statement" then
      return false
    end
    -- Default: bare prose "fit" is the common English noun/verb/adjective ("a poor
    -- fit", "these fit", "fit equally well"); the FIT directive is rare and written
    -- in code (`FIT`) or as "the FIT directive/statement", both caught above.
    return true
  end

  -- "push" as verb: "push the", "to push"
  if w == "push" then
    if next == "instruction" or next == "performs" then
      return false
    end
    if prev == "to" or prev == "will" or prev == "can" or prev == "you" or
       prev == "we" or prev == "they" or prev == "i" or prev == "just" or
       prev == "then" or prev == "instead" or prev == "must" or prev == "should" or
       prev == "would" or prev == "could" or prev == "does" or prev == "do" then
      return true
    end
    if next == "the" or next == "a" or next == "it" or next == "them" or
       next == "that" or next == "this" or next == "those" or next == "these" or
       next == "work" or next == "data" or next == "more" or next == "everything" or
       next == "responsibility" or next == "logic" or next == "computation" then
      return true
    end
    -- Default: the verb/noun ("on each push", "the push operation", "both push
    -- their own"); "the push instruction" is caught above.
    return true
  end

  -- "pop" as verb/noun: "pop the", "to pop"
  if w == "pop" then
    if prev == "to" or prev == "will" or prev == "can" then
      return true
    end
    if next == "the" or next == "a" or next == "it" or next == "them" or
       next == "off" then
      return true
    end
    if next == "instruction" or next == "performs" then
      return false
    end
    return false
  end

  -- "ret" - rarely English, almost always instruction
  if w == "ret" then
    return false
  end

  -- "rep" - rarely English alone, usually instruction
  if w == "rep" then
    return false
  end

  -- "neg" - rarely English alone, usually instruction
  if w == "neg" then
    return false
  end

  -- "abs" - could be "abs" (abbreviation) but usually instruction in this context
  if w == "abs" then
    if prev == "the" then
      return true
    end
    return false
  end

  -- "rev" - could be abbreviation, but usually instruction
  if w == "rev" then
    -- An abbreviation like "Rev. 2". The period arrives in `suffix`: next_word is
    -- letters only, so the earlier `next == "."` test could never match.
    if suf:match("^%.") then
      return true
    end
    -- A silicon revision: "Rev C", "Rev B/C" -- "Rev" then a single capital letter.
    -- Checked on next_word's ORIGINAL case (next is lowercased above). Without it,
    -- plain prose "on Rev B/C silicon" printed as "On REV B/C silicon" in a released
    -- Assembly Reference (p209), and "Rev C" in P2 Errata v0.3.0's draft did the same.
    if next_word and next_word:match("^%u$") then
      return true
    end
    return false
  end

  -- "ones" as English plural noun (the common prose case). Like and/or/not above,
  -- default to English and only treat it as the ONES popcount instruction on an
  -- explicit signal ("ones instruction" / "ones count"). A bare "<adj> ones"
  -- (short ones, few ones, ...) is English — an adjective allowlist can never be
  -- complete, so the prior allowlist leaked "ONES" into prose. An author who means
  -- the instruction writes it all-caps or in inline code, both handled elsewhere.
  if w == "ones" then
    if next == "instruction" or next == "count" then
      return false
    end
    return true
  end

  -- "skip" as verb: "skip the", "to skip"
  if w == "skip" then
    if prev == "to" or prev == "will" or prev == "can" then
      return true
    end
    -- Only a LOWERCASE "skip" gets the two rules below: an author who writes
    -- "SKIP pattern" means the instruction's, and it is left as written.
    -- "skip pattern(s)" is the domain's noun phrase (the bits EXECF/XBYTE hand to
    -- SKIPF are a "skip pattern" too); it printed as "SKIP pattern" 31 times in the
    -- XBYTE guide v1.1.0, naming an instruction the sentence was not about.
    -- "Skip Pattern" is the same phrase in a title.
    if word ~= word:upper() and (next == "pattern" or next == "patterns" or
       next == "sequence" or next == "sequences") then
      return true
    end
    -- "GETBRK reports skip and execution state"
    if word == "skip" and prev == "reports" then
      return true
    end
    -- After a subject or a modal it is the verb: "three of the four patterns skip",
    -- "which it may skip". (XBYTE v1.1.1 first build printed "patterns SKIP".)
    if word == "skip" and (prev == "patterns" or prev == "pattern" or prev == "bits" or
       prev == "it" or prev == "they" or prev == "which" or prev == "that" or
       prev == "would" or prev == "may" or prev == "might" or prev == "must" or
       prev == "not" or prev == "does" or prev == "cannot") then
      return true
    end
    if next == "the" or next == "a" or next == "over" or next == "to" then
      return true
    end
    if next == "instruction" or next == "performs" then
      return false
    end
    return false
  end

  -- "debug" as verb/noun: "debug the", "to debug"
  if w == "debug" then
    if prev == "to" or prev == "will" or prev == "can" or prev == "the" or
       prev == "a" then
      return true
    end
    if next == "the" or next == "a" or next == "this" or next == "mode" or
       next == "output" or next == "message" then
      return true
    end
    if next == "instruction" or next == "performs" then
      return false
    end
    -- "debug()" names the Spin2 statement
    if suf:match("^%(") then
      return false
    end
    -- Default: the common English word ("debug interrupt", "debug session", "without
    -- debug"). The statement is written `DEBUG`, DEBUG or debug().
    return true
  end

  -- "sets" as verb: "sets direction", "sets the", "DIRZ sets"
  -- The SETS instruction is rare in prose; "sets" is almost always the verb
  if w == "sets" then
    -- If followed by instruction keyword, it's the instruction
    if next == "instruction" or next == "performs" then
      return false
    end
    -- "sets direction", "sets the", "sets a" - all verb usage
    if next == "direction" or next == "the" or next == "a" or next == "an" or
       next == "it" or next == "this" or next == "that" then
      return true
    end
    -- Previous word is an instruction (like DIRZ) - this "sets" is the verb
    -- describing what that instruction does
    if is_mnemonic(prev) then
      return true
    end
    -- Default for "sets" - treat as English verb (very common)
    return true
  end

  -- Default: not English context (treat as instruction)
  return false
end

-- Check if paragraph content is in instruction header area (before Explanation)
-- These areas already have proper formatting and shouldn't be double-processed
local function is_instruction_header_area(elements)
  local full_text = ""
  for _, elem in ipairs(elements) do
    if elem.t == "Str" then
      full_text = full_text .. elem.text
    elseif elem.t == "Strong" then
      full_text = full_text .. pandoc.utils.stringify(elem)
    end
  end

  -- Patterns indicating instruction header area:
  -- Syntax lines with operand placeholders
  if full_text:match("{#}") or full_text:match("Dest,") or full_text:match(", Src") or
     full_text:match("{WC") or full_text:match("{WZ") or full_text:match("WCZ}") then
    return true
  end

  -- Result line
  if full_text:match("^Result:") then
    return true
  end

  -- Related line
  if full_text:match("^Related:") then
    return true
  end

  -- Category/one-liner (contains instruction category links)
  if full_text:match("Instruction%]") or full_text:match("Directive%]") or
     full_text:match("Constant%]") then
    return true
  end

  return false
end

-- Check if a Plain block (bullet item) is an operand description
local function is_operand_description(elements)
  local full_text = ""
  for _, elem in ipairs(elements) do
    if elem.t == "Str" then
      full_text = full_text .. elem.text
    end
  end

  -- Operand description patterns: starts with operand name
  if full_text:match("^Dest ") or full_text:match("^Src ") or
     full_text:match("^D ") or full_text:match("^S ") or
     full_text:match("^WC,") or full_text:match("^WZ,") or
     full_text:match("^The ") then
    return true
  end

  return false
end

-- Uppercase mnemonics in a single line of code (stops at comment)
local function uppercase_mnemonics_in_line(line)
  local comment_start = line:find("'")
  local code_part = comment_start and line:sub(1, comment_start - 1) or line
  local comment_part = comment_start and line:sub(comment_start) or ""

  local result = {}
  local i = 1
  local len = #code_part

  while i <= len do
    local char = code_part:sub(i, i)

    if char:match("%a") then
      local word_start = i
      while i <= len and code_part:sub(i, i):match("[%a%d]") do
        i = i + 1
      end
      local word = code_part:sub(word_start, i - 1)

      local char_before = word_start > 1 and code_part:sub(word_start - 1, word_start - 1) or ""
      local char_after = i <= len and code_part:sub(i, i) or ""

      -- A hyphen that JOINS two alphanumeric runs makes a compound token -- a
      -- filename or a hyphenated term (single-long-packed-record.spin2,
      -- not-taken, p2-io-and-smart-pins-user-guide, 1..4-byte). Those are not
      -- Spin2 code and must not be uppercased: doing so corrupts the name and,
      -- for a filename, points the reader at a file that does not exist.
      -- Require the char BEYOND the hyphen to be alphanumeric, so a genuine
      -- subtraction ("x - long", "#-1") and a leading unary minus are untouched.
      local prev2 = word_start > 2 and code_part:sub(word_start - 2, word_start - 2) or ""
      local next2 = (i + 1) <= len and code_part:sub(i + 1, i + 1) or ""
      -- A word right after "--" is a command option (pnut-ts --debug). Options are
      -- case-sensitive: the compiler rejects "--DEBUG".
      local joined_left  = char_before == "-" and prev2:match("[%w_-]") ~= nil
      local joined_right = char_after  == "-" and next2:match("[%w_]") ~= nil

      local is_part_of_identifier = char_before:match("[%w_]") or char_after:match("[%w_]")
                                    or joined_left or joined_right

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

-- Uppercase mnemonics in a code block.
-- IMPORTANT: blank lines MUST be preserved. The previous implementation dropped
-- every blank line (its guard skipped empty lines unless the whole block ended
-- in a newline, which pandoc CodeBlock text never does), which collapsed the
-- visual separation between PUB/PRI methods in rendered code. We now split on
-- each newline exactly, keeping empties, and only trim the single phantom empty
-- that appears when the original text did not end in a newline.
local function uppercase_mnemonics_in_code(text)
  local had_trailing_nl = text:sub(-1) == "\n"
  local lines = {}
  for line in (text .. "\n"):gmatch("(.-)\n") do
    table.insert(lines, uppercase_mnemonics_in_line(line))
  end
  if not had_trailing_nl and #lines > 0 and lines[#lines] == "" then
    table.remove(lines)
  end
  return table.concat(lines, "\n")
end

-- Process code blocks
function CodeBlock(block)
  block.text = uppercase_mnemonics_in_code(block.text)
  return block
end

-- Process inline code
function Code(el)
  el.text = uppercase_mnemonics_in_code(el.text)
  return el
end

-- Process paragraph text - bold mnemonics with grammar awareness
function Para(para)
  local elements = para.content

  -- Skip instruction header areas (syntax lines, Result, Related, etc.)
  if is_instruction_header_area(elements) then
    return para
  end

  local new_content = {}

  for i, elem in ipairs(elements) do
    if elem.t == "Str" then
      local word = elem.text
      local word_lower = word:lower()

      -- Strip trailing punctuation for matching
      local core_word = word:match("^(%a+)")
      local suffix = core_word and word:sub(#core_word + 1) or ""

      if core_word and is_mnemonic(core_word) then
        -- Get previous and next words for context
        local prev_word = nil
        local next_word = nil

        -- Look backward for previous word
        for j = i - 1, 1, -1 do
          if elements[j].t == "Str" then
            prev_word = elements[j].text:match("(%a+)")
            break
          elseif elements[j].t == "Space" or elements[j].t == "SoftBreak" then
            -- continue looking
          else
            break
          end
        end

        -- Look forward for next word
        for j = i + 1, #elements do
          if elements[j].t == "Str" then
            next_word = elements[j].text:match("(%a+)")
            break
          elseif elements[j].t == "Space" or elements[j].t == "SoftBreak" then
            -- continue looking
          else
            break
          end
        end

        -- Check if this is an ambiguous word needing grammar analysis
        local should_mark = true
        if is_ambiguous(core_word) then
          if is_english_context(core_word, prev_word, next_word, suffix) then
            should_mark = false
          end
        end

        if should_mark then
          -- Uppercase the mnemonic — NO bold (uppercase carries identity; v3.0 policy)
          table.insert(new_content, pandoc.Str(core_word:upper()))
          if suffix ~= "" then
            table.insert(new_content, pandoc.Str(suffix))
          end
        else
          -- Keep as-is
          table.insert(new_content, elem)
        end
      else
        table.insert(new_content, elem)
      end
    else
      table.insert(new_content, elem)
    end
  end

  para.content = new_content
  return para
end

-- Also process plain blocks (like in list items)
function Plain(plain)
  local elements = plain.content

  -- Skip operand description bullets (Dest is..., Src is..., etc.)
  if is_operand_description(elements) then
    return plain
  end

  local new_content = {}

  for i, elem in ipairs(elements) do
    if elem.t == "Str" then
      local word = elem.text
      local core_word = word:match("^(%a+)")
      local suffix = core_word and word:sub(#core_word + 1) or ""

      if core_word and is_mnemonic(core_word) then
        local prev_word = nil
        local next_word = nil

        for j = i - 1, 1, -1 do
          if elements[j].t == "Str" then
            prev_word = elements[j].text:match("(%a+)")
            break
          elseif elements[j].t == "Space" or elements[j].t == "SoftBreak" then
            -- continue
          else
            break
          end
        end

        for j = i + 1, #elements do
          if elements[j].t == "Str" then
            next_word = elements[j].text:match("(%a+)")
            break
          elseif elements[j].t == "Space" or elements[j].t == "SoftBreak" then
            -- continue
          else
            break
          end
        end

        local should_mark = true
        if is_ambiguous(core_word) then
          if is_english_context(core_word, prev_word, next_word, suffix) then
            should_mark = false
          end
        end

        if should_mark then
          -- Uppercase the mnemonic — NO bold (uppercase carries identity; v3.0 policy)
          table.insert(new_content, pandoc.Str(core_word:upper()))
          if suffix ~= "" then
            table.insert(new_content, pandoc.Str(suffix))
          end
        else
          table.insert(new_content, elem)
        end
      else
        table.insert(new_content, elem)
      end
    else
      table.insert(new_content, elem)
    end
  end

  plain.content = new_content
  return plain
end

-- Allow a line break after the slash in a list of all-caps names ("RDLONG/WRLONG").
-- These names never hyphenate (see Pandoc below), so without this a long list has
-- no break point and runs past the margin. Two longer words of prose joined by a slash
-- ("load/store") get the same break: TeX would otherwise print "load-" and "/store".
-- A short pair ("and/or") and a web address are untouched.
-- The leading \kern0pt keeps the list's first name whole: TeX considers only the first
-- word after a space for hyphenation, an explicit kern ends that search, and an
-- exception does not reach a word with a slash directly after it.
local function break_after_slash(str)
  local text = str.text
  local inlines = {}
  local start = 1
  local address = text:match("://") or text:match("%w%.%w")
  for pos in text:gmatch("()/") do
    local before, after = text:sub(1, pos - 1), text:sub(pos + 1)
    if (before:match("%u%u[%w_]*$") and after:match("^%u%u"))
        or (not address and before:match("%a%a%a%a$") and after:match("^%a%a%a%a")) then
      if start == 1 then
        table.insert(inlines, pandoc.RawInline("latex", "\\kern0pt{}"))
      end
      table.insert(inlines, pandoc.Str(text:sub(start, pos)))
      table.insert(inlines, pandoc.RawInline("latex", "\\allowbreak{}"))
      start = pos + 1
    end
  end
  if start == 1 then
    return nil
  end
  if start <= #text then
    table.insert(inlines, pandoc.Str(text:sub(start)))
  end
  return inlines
end

-- The passes above leave a mnemonic and its suffix as two adjacent Strs ("RDLONG",
-- "/WRLONG"), so adjacent Strs are joined before a list is looked for.
local function breaks_in_inlines(inlines)
  local joined = {}
  for _, inline in ipairs(inlines) do
    local last = joined[#joined]
    if inline.t == "Str" and last and last.t == "Str" then
      last.text = last.text .. inline.text
    else
      table.insert(joined, inline)
    end
  end
  local result = {}
  for _, inline in ipairs(joined) do
    local split = inline.t == "Str" and break_after_slash(inline) or nil
    if split then
      for _, part in ipairs(split) do
        table.insert(result, part)
      end
    else
      table.insert(result, inline)
    end
  end
  return result
end

local function breaks_in_block(block)
  return pandoc.walk_block(block, { Inlines = breaks_in_inlines })
end

-- Exempt the document's all-caps names from hyphenation. A name broken at a line end
-- ("RF-VARS") reads as a name with a hyphen in it. TeX matches an exception in either
-- case, so an all-caps word that also appears as an ordinary word ("STANDARD" beside
-- "standard") is left out, or the ordinary word could no longer break and its line
-- would run past the margin. A mnemonic is always exempt. The five-letter floor is
-- TeX's own: with its default minimums a shorter word cannot hyphenate.
function Pandoc(doc)
  local caps = {}
  local ordinary = {}
  pandoc.walk_block(pandoc.Div(doc.blocks), {
    Str = function(str)
      for word in str.text:gmatch("%a+") do
        if word:match("^%u+$") then
          if #word >= 5 then
            caps[word] = true
          end
        elseif word:match("^%u?%l+$") then
          ordinary[word:lower()] = true
        end
      end
    end
  })
  local words = {}
  for word in pairs(caps) do
    local lower = word:lower()
    if is_mnemonic(lower) or not ordinary[lower] then
      table.insert(words, word)
    end
  end
  if #words > 0 then
    table.sort(words)
    table.insert(doc.blocks, 1, pandoc.RawBlock("latex",
      "\\hyphenation{" .. table.concat(words, " ") .. "}"))
  end
  return doc
end

return {
  { CodeBlock = CodeBlock },
  { Code = Code },
  { Para = Para },
  { Plain = Plain },
  { Para = breaks_in_block, Plain = breaks_in_block },
  { Pandoc = Pandoc }
}
