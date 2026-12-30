```{=latex}
% ISP cover standard (p2kb-platform-isp-cover). This is an Iron Sheep
% Productions-only document: no P2 Knowledge Base banner, no Parallax mark.
\ispcoverband{Claude Code Privacy}{For Propeller 2 Developers}

\begin{center}
\vspace{1.2cm}
{\fontsize{30}{36}\selectfont\bfseries \DocTitle\par}
\vspace{0.6cm}
{\Large\itshape\begin{minipage}{0.72\linewidth}\centering \DocSubtitle\end{minipage}\par}
\vspace{0.8cm}
{\large \DocDate\par}
\vspace{0.15cm}
{\large\color{blue}Version \DocVersion\par}

\vfill
\begin{tcolorbox}[
  colback=gray!5,
  colframe=gray!40,
  boxrule=1pt,
  width=0.85\textwidth,
  center,
  title={\bfseries\color{black} In This Guide},
  colbacktitle=gray!15,
  coltitle=black
]
\begin{itemize}[leftmargin=*, itemsep=1pt, topsep=2pt]
\item What leaves your computer, and what Anthropic does with it
\item Setting up a private project
\item Keeping secrets out of your Spin2, and out of your build output
\item Working with confidential code
\item Everyday examples, FAQ, and a quick reference card
\end{itemize}
\end{tcolorbox}
\end{center}

\vfill
\ispcovermark

\clearpage
\pagestyle{fancy}
\ispcopyrightmark
```

## Copyright and License

Copyright © 2025–2026 Iron Sheep Productions, LLC.

This work is licensed under the Creative Commons Attribution–ShareAlike 4.0 International License (CC BY-SA 4.0).

You are free to:

- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:

- **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made.
- **ShareAlike** — If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original.

To view the full license, visit: https://creativecommons.org/licenses/by-sa/4.0/

### Trademarks

Parallax, Propeller, Spin, and the Parallax logo are trademarks of Parallax Inc. This license grants permissions under copyright only; it does not grant rights to use these trademarks, and adapted or redistributed copies must not imply endorsement by, or official status with, Iron Sheep Productions, LLC.

Claude and Claude Code are products of Anthropic, which did not write or review this guide.

### Revision History

| Version | Date | In brief |
|--------|------------|------------------------------|
| 2.0.0 | Dec 2026 | Rewritten from Anthropic's current pages |
| 1.0 | Sep 2025 | First release |

```{=latex}
\clearpage
```


## Welcome

Claude Code is a good partner for Propeller 2 work: it writes and debugs Spin2 and PASM2, explains instructions, and builds and tests from the command line. It does that by working inside your project, so what it can read there matters to your privacy.

This guide shows you what leaves your computer, what you control, and how to set up a P2 project so your secrets and your employer's stay where they belong.

**Three facts decide most privacy questions:**

1. **Claude Code runs on your computer and reads your files.** You don't choose each piece of code it sees. You choose the folder it works in and the files it may not read.
2. **What it reads goes to Anthropic.** Your prompts are sent over the network, and so are the file contents and command output it works from. An encrypted connection protects them on the way.
3. **What Anthropic may do with it depends on your account and its settings.** Check yours before you open a private project.

### If You Used Version 1.0

Version 1.0 of this guide, from September 2025, said that Claude Code could not read your files, sent no usage data, did not train on your work by default, and kept no lasting record. Please don't rely on those statements. If you opened a confidential project on the strength of them, go through *Set Up Before You Start*, and see *What if I already shared something confidential?* in the FAQ.

## What Leaves Your Computer

Claude Code itself runs locally. The model that does the thinking runs elsewhere, so each request carries the conversation to it.

**Sent as part of the conversation:**

- what you type, and any text or picture you paste
- the contents of files Claude reads, including your source, its own saved notes, and any `CLAUDE.md` in the project folder or the folders above it
- the output of commands it runs: compiler messages, listings, search results, `debug()` logs
- answers from any MCP server it uses

**Kept on your own computer as well:**

- A transcript of every session, in **plain text**, under `~/.claude/projects/`. It includes file contents and command output. Claude Code deletes transcripts after 30 days unless you change that; those from Claude Desktop have no age limit by default.
- The prompts you typed, in `~/.claude/history.jsonl`. These stay until you delete them.
- Notes Claude saves for itself about a project ("auto memory"). A new session loads them again, so starting a new conversation doesn't clear them.

Anyone who can read your user account's files can read all of these.

**When you use a cloud session,** your repository is cloned to a virtual machine that Anthropic manages by default, and Anthropic stores the transcript.

## What Anthropic Does with It

*This section was checked against Anthropic's pages in December 2026. These terms change. The links under Resources are the authority; this is a summary to help you find your way.*

### Training and Retention

| Your account | Used to train models? | Kept how long? |
|----------|----------------|--------------|
| **Free, Pro, Max, Ultra** | Yes, when the model-improvement setting is on. You choose. | Up to 5 years with the setting on; 30 days with it off |
| **Team, Enterprise, API** | No, unless the customer chooses to provide its data for that | 30 days |
| **Enterprise with zero data retention** | No, unless the customer chooses to provide its data for that | Not kept, with exceptions: some models, the law, and misuse. A personal login isn't covered. Ask your account team |

**Look at your own setting; don't assume it.** For a personal account it is at <https://claude.ai/settings/data-privacy-controls>. Turning it off covers your earlier sessions too, but data already in a training run stays there.

Three things fall outside that table:

- **Feedback.** `/feedback`, `/bug`, and `/share` send your conversation, code included, and other recent sessions from the project if you choose them. It is kept for 5 years, and on a personal account it may be used for training even with the setting off.
- **Safety review.** On a personal account, a session flagged as breaking the usage policy can be kept for up to 2 years, and may be used for training even with the setting off.
- **The "How is Claude doing?" question.** Your answer records only the rating. A second question may ask to look at your transcript. **Yes** uploads it, source code included, to be kept for up to 6 months.

### Usage Data

Claude Code also sends information about itself. Connected directly to Anthropic, it does this unless you turn it off:

| What | Contains | Turn it off with |
|---------|-------------|--------------|
| Usage metrics | Speed, reliability, usage patterns. Never code, prompts, or file paths | `DISABLE_TELEMETRY=1` |
| Error reports (Pro, Max, and Ultra) | Claude Code's own errors, with known patterns of secrets and paths removed | `DISABLE_ERROR_REPORTING=1` |
| The `/feedback` command | Your conversation, but only when you send it | `DISABLE_FEEDBACK_COMMAND=1` |

These are environment variables. One more turns off all three at once, and stops automatic updates too:

```
CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
```

If you reach Claude through Amazon Bedrock, Google Cloud, or Microsoft Foundry, these three are off by default, and that provider's terms apply too.

## Set Up Before You Start

Work through this once for each private project.

### 1. Check What You're Allowed to Share

- [ ] Read your company's AI policy.
- [ ] Read any NDA that covers the project. Vendor data sheets and customer specifications in the folder count.
- [ ] Use the account your company intends for its work. A personal account has different terms.

### 2. Start in the Right Folder

Start Claude Code in the project's own folder, never in your home folder or the folder that holds all your projects. It can read that folder and everything under it without asking.

**A folder is a starting point, not a wall.** In auto mode, the usual starting mode, Claude can read files outside the folder without asking you. Steps 3 and 4 close that door. Even then, a command you approve can reach anything your account can.

### 3. Choose Who Approves

Current versions start in **auto mode**: a second model reviews Claude's actions, and you see few questions. For confidential work, start in **Manual mode**, where Claude asks you before it edits files, reads outside the folder, or runs most commands:

```command
claude --permission-mode manual
```

Reading files in the project folder needs no approval in either mode. Neither do commands that only read there, such as `cat` and `grep`. That is what the next step is for.

### 4. Block the Files It Must Not Read

Put deny rules in `.claude/settings.json` in the project folder:

```
{
  "permissions": {
    "defaultMode": "default",
    "blockReadsOutsideWorkingDirectories": true,
    "deny": [
      "Read(confidential/**)",
      "Read(*.key)"
    ]
  }
}
```

- `defaultMode` set to `default` is Manual mode, for sessions you start in a terminal here. The VS Code extension doesn't read it from this file, so choose the mode there yourself.
- `blockReadsOutsideWorkingDirectories` makes Claude's file tools refuse to read outside the folder, in every mode.
- `deny` lists what it may not read inside the folder, in every mode.

Then check that it works. Type `/permissions` to see the rules, and ask Claude to read a file you blocked. It should be refused.

**Know what these rules don't cover.** They are aimed at Claude's own file tools, and at commands it recognizes such as `cat`. A search of the whole folder with `grep -r` can still show a blocked file's text, and needs no approval. A script that opens the file itself, or an MCP server, gets past them too. `.gitignore` doesn't block reading, and a `.claudeignore` file has no effect.

**So treat the rules as a second lock.** The first is not having the file there. For anything you truly cannot expose, keep it off the computer Claude works on, or run Claude Code in a container or virtual machine that doesn't hold it.

## Keep Secrets Out of Your Spin2

P2 projects collect secrets too: a Wi-Fi password, a server key, an unlock code. Typed into your main program, they are sent the first time Claude reads the file.

### Give Secrets Their Own Object

Put them in one small file, `secrets.spin2`:

```spin2
'' Secrets for this product. This copy holds dummy values.

PUB wifiPassword() : pText
'' Return the address of the Wi-Fi password, a zero-ended string.
''
'' @returns pText - address of the password

    pText := @wifiText

DAT { secret text }

    wifiText    BYTE    "DUMMY-PASSWORD", 0
```

Your program names the object and never shows the value:

```spin2
OBJ { objects }

    secrets : "secrets"

PUB main() | pPassword
'' Join the network.
''

' Local Variables:
' @local pPassword - address of the Wi-Fi password

    pPassword := secrets.wifiPassword()
```

**Keep only the dummy copy in the folder Claude works in.** The file with the real values lives somewhere else. For a real build, copy the project to a second folder, replace `secrets.spin2` there, and compile it yourself.

Claude can then read, build, and study everything, because there is nothing in its folder to find.

### Your Build Output Holds the Secrets Too

This is why the second folder matters. **The compiler copies the password into what it builds.** We tested it with `pnut-ts`: a password in a separate object appeared as readable text in the main program's `.bin` and `.lst` files, and also in `.binary`, `.obj`, `.flash`, `__pre.spin2`, and `.pnut-cache` when those were made. A listing is just what Claude opens when it studies your generated code.

If Claude must test with the real password, to join your network for example, then its folder holds the secret. Use one made for testing, such as a guest network's, and do the following:

- Add `secrets.spin2` and every kind of build output to your deny rules and to `.gitignore`.
- Don't print a secret with `debug()`. It would go to the log, and Claude reads logs.
- Delete the build output when you finish.

Take care, too, before you post a `.bin` or send it to anyone, with or without AI.

### Your Git History Remembers

Moving a password out of a file doesn't remove it from earlier commits, and Claude can read your project's history without asking. If a real secret was ever committed, replace it at its source.

### If a Secret Gets Out

Change it. Treat any password or key that reached a conversation as known, and replace it at its source. Removing it from the file later doesn't take it back.

## Work with Confidential Code

Not everything private is a password. Your own algorithm, a customer's product, or an unannounced design needs a decision: may Claude read it at all?

### Three Ways to Work

| Your situation | How to work |
|---------------|----------------------------|
| The code is yours, or your company approves | Open the project. Use the setup in this guide |
| One part is confidential | Take that part out and give Claude its interface |
| All of it is confidential | Don't open the project. Ask general questions from an empty folder |

For the last two, use Manual mode and the block on outside reads, so Claude doesn't go looking for the rest. In an empty folder, copy the settings file there first.

### Share the Interface, Not the Secret

A **stub** is a method with the real name and parameters, and nothing of yours inside. Keep the real object outside the project folder and leave the stub in its place:

```spin2
'' Stand-in for the real filter object, which is kept elsewhere.

PUB filterSample(sample) : filtered
'' Filter one signed 16-bit sample. The stub returns it unchanged.
''
'' @param sample - signed 16-bit input
'' @returns filtered - signed 16-bit output

    filtered := sample
```

Claude can now write and test everything around the filter. You build with the real object in a second folder, and test the complete product yourself.

If the real object was ever committed, it is still in the project's git history. Give Claude a fresh copy of the files without the `.git` folder.

### Ask the General Question

Often you don't need to show the code at all. Describe the P2 problem and leave out the product:

| Instead of this | Ask this |
|------------------|------------------|
| "Here is the motor control for our new drone…" | "How do I make three PWM pins update together?" |
| "Our patent-pending sensor fusion needs…" | "How do I read eight sensors in turn within 100 microseconds?" |
| "Our medical device checks these biomarkers…" | "How do I average 64 ADC samples in PASM2?" |

Give the facts that shape the answer: clock speed, pins, timing, data sizes. Leave out the ones that only identify you: product names, customers, serial formats, tuning values.

**Taking out names is a help, not a guarantee.** An unusual algorithm is still recognizable with every name changed. If the method itself is the secret, don't share it.

## Three Everyday Examples

### Debugging a Smart Pin

You have a serial output that stays silent. Copy the few lines that matter into an empty folder, with the product left out:

```spin2
'' Question for Claude: why does nothing come out of this pin?

CON { serial settings }

    _clkfreq = 200_000_000
    TX_PIN   = 20
    BAUD     = 115_200

PUB main() | bitTiming
'' Send one character as asynchronous serial.
''

' Local Variables:
' @local bitTiming - clocks per bit in the top word, data bits - 1 below

    bitTiming := ((clkfreq / BAUD) << 16) | 7
    wrpin(TX_PIN, P_ASYNC_TX | P_OE)
    wxpin(TX_PIN, bitTiming)
    wypin(TX_PIN, "A")
    repeat
```

That is enough to find the fault, and it says nothing about the product. (The smart pin is never enabled. Put `PINLOW(TX_PIN)` before the `wypin()`.)

### Speeding Up a Loop

**Share** the operation, its limits, and what you measured: "This loop takes 850 clocks and I need fewer than 600."

**Keep back** your tuning values and what the loop controls. Ordinary numbers of the same size work as well for timing.

### Learning a Feature

Questions such as "How do I use `QROTATE` to turn a point?" or "What are the three parameters of `QSIN()`?" reveal nothing private. Ask them freely, from an empty folder or an open-source project.

## A Safe Working Day

**Before you start**

- [ ] You're in the right folder, on the right account.
- [ ] No new secret has crept into a source file.
- [ ] Confidential files are out of the folder, and the rules are in place.

**While you work**

- [ ] Read a command before you approve it. What will it read, and where will that go?
- [ ] Look before you paste. A log or screenshot can carry more than you meant.
- [ ] Connect only MCP servers you trust. Each one receives what Claude sends it.
- [ ] Let web searches use general words. A search leaves your computer too.

```{=latex}
\Needspace{10\baselineskip}
```

**When you finish**

- [ ] Commit your own work. A conversation isn't a backup.
- [ ] If the project was sensitive, clear Claude Code's local record of it:

```command
claude purge ~/work/my-project --dry-run
claude purge ~/work/my-project
```

The first line shows what would go. The second asks, then deletes the project's transcripts and saved notes from your computer. It doesn't touch your project, or Anthropic's copies. Pictures you pasted stay in a temporary folder until Claude Code clears them later. (In older versions the command is `claude project purge`.)

## Check What Claude Writes

Privacy is half of using AI safely. The other half is not trusting its answers too soon. Claude can be wrong about the P2 and sound certain.

- Compile everything.
- Test on real P2 hardware before you depend on it, above all where a mistake could damage a board or hurt someone.
- Check instruction details and timing against Parallax's documentation.
- Review code for your product as you would a colleague's. You're responsible for what ships.

## FAQ

**Can other developers see my code?**
People who can open your computer account can read the transcripts. A cloud session can be shared with teammates. A company account has administrators: ask yours what they can see.

**Does Claude learn from my code?**
On a personal account, yes if the model-improvement setting is on, and in a few cases when it is off. On a company account, no unless your company chose it. See *What Anthropic Does with It*.

**Does Claude remember my last project?**
Not in the conversation, but it may have saved notes. Type `/memory` to see them or to turn them off.

**Can I use Claude Code for a commercial product?**
Yes. Follow your company's policy and your NDAs. For a personal account, Anthropic's terms leave you the rights in what you submit and, while you keep to those terms, assign you its rights, if any, in what Claude writes for you. A company account has its own agreement.

**Should I let it see my whole project?**
If the project is yours or public, yes: it does better work with the whole picture. If part is confidential, move that part out first.

```{=latex}
\Needspace{6\baselineskip}
```

**What if I already shared something confidential?**

1. Stop the session. Don't report it with `/feedback`: that sends the conversation again.
2. Replace any password or key.
3. Check your model-improvement setting.
4. Delete the copies: `claude purge` for your computer, and on claude.ai, search Settings for **Delete sessions stored by Anthropic**. A cloud session is deleted separately, at claude.ai/code.
5. Tell your company or customer if your agreement calls for it.

**Is it fine for hobby projects?**
Yes. There's less to protect. Keep your Wi-Fi password in its own object all the same.

## Quick Reference Card

| Share freely | Prepare first | Keep away from Claude |
|---------------|---------------|---------------|
| Questions about the P2 | Product code: check your policy | Passwords and keys |
| Open-source code | Custom protocols: take out names | Listings and binaries that contain them |
| Your own hobby projects | Logs and screenshots: look first | Customer data |
| Published algorithms | One confidential object: use a stub | Anything your NDA covers |

**Five things to check:** the model-improvement setting · the folder you start in · Manual mode · reads outside the folder blocked · only dummy secrets in the folder

## Resources

**Anthropic, on Claude Code**

- Data usage: <https://code.claude.com/docs/en/data-usage>
- Security: <https://code.claude.com/docs/en/security>
- Permissions and deny rules: <https://code.claude.com/docs/en/permissions>
- Local storage: <https://code.claude.com/docs/en/claude-directory>
- Privacy Center: <https://privacy.anthropic.com>
- Consumer terms: <https://www.anthropic.com/legal/consumer-terms>
- Commercial terms: <https://www.anthropic.com/legal/commercial-terms>

**Propeller 2**

- Parallax: <https://www.parallax.com/propeller-2>
- P2 Knowledge Base: <https://github.com/ironsheep/P2-Knowledge-Base>

*This is general information, not legal advice. Your policies and agreements come first.*


