# Set up Spider Reach

These steps are for a coding agent. Do them in order, and tell the person what each command
does before you run it. Stop if a step fails, and show the error.

## 1. Install the program

macOS or Linux, arm64 or x86_64:

```bash
curl -fsSL https://spider.cloud/install/spider-agent.sh | sh
export PATH="$HOME/.local/bin:$PATH"
spider-agent --version
```

A new shell does not keep the `export` line. If a later step says `command not found`, call
the program as `"$HOME/.local/bin/spider-agent"`. If the folder was not on the person's PATH,
offer to add the `export` line to their shell profile, so they can run the commands too.

You need 0.10.0 or later. If an older version is installed, run `spider-agent update`.

## 2. Read a first page

This needs no account. It reads the start of a talk on YouTube.

```bash
spider-agent reach youtube transcript https://youtu.be/arj7oStGLkU --max-tokens 800
```

Show the person the first lines. If the service asks for a sign-in, go to step 3.

## 3. Sign the person in

Search and `watch` need a Spider Cloud account. Reading a page works without one, at a low
rate limit. Ask the person before you start.

```bash
spider-agent login --device --no-wait
```

It prints a link and a code. Give both to the person. They open the link, create an account
or sign in, and approve the code. When they say it is done, run:

```bash
spider-agent login --device --resume
```

Do not ask the person to paste a key or a password into the chat.

## 4. Connect the agents on this computer

Show what will change, then make the change once the person agrees.

```bash
spider-agent setup --dry-run
spider-agent setup
```

It keeps every other server that a client has. The client may need a restart.

Then ask the person if you may add the skill. It tells an agent which command to run, so you
still know it in the next session. In Claude Code:

```bash
claude plugin marketplace add spider-rs/spider-reach
claude plugin install spider-reach@spider-reach
```

In Codex:

```bash
codex plugin marketplace add spider-rs/spider-reach
codex plugin add spider-reach@spider-reach
```

In another agent, run `npx skills add spider-rs/spider-reach`.

## 5. Prove that it works

```bash
spider-agent reach channels
spider-agent reach read https://github.com/tokio-rs/tokio
```

## 6. Report

Tell the person:

- which version you installed, and where
- which agents you connected
- what `spider-agent credits` says is left
- one question they can ask you now, such as "What are people saying about this on Hacker News?"

From here, follow
[the skill](https://raw.githubusercontent.com/spider-rs/spider-reach/main/skills/spider-reach/SKILL.md)
when you read the web.
