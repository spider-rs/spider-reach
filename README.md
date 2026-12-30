# Spider Reach

Give your coding agent the web: search, GitHub, YouTube, LinkedIn, Hacker News and any page
you can link to. Every page opens in a remote browser at [Spider Cloud](https://spider.cloud),
so nothing runs in the browser on your computer, and you can watch it live in your terminal.

![Claude and Codex each search Hacker News in a remote browser, drawn in two terminals](media/agents.gif)

Claude and Codex each got the same task and their own remote browser. This recording uses a
short script on Spider's browser API. `spider-agent watch` draws the same view.

## Start

Paste this into Claude Code, Codex, Cursor or any agent that can run a command.

```text
Set up Spider Reach by following https://raw.githubusercontent.com/spider-rs/spider-reach/main/install.md
```

The agent installs one program, reads a first page without an account, and sends you a link
to sign up when it needs more.

To do it yourself:

```bash
curl -fsSL https://spider.cloud/install/spider-agent.sh | sh
export PATH="$HOME/.local/bin:$PATH"
spider-agent scrape https://example.com
spider-agent login
spider-agent setup
```

`login` opens Spider Cloud, where you create an account or sign in. `setup` connects the
agents it finds on your computer and keeps their other servers.

## What your agent can read

<!-- channels:start -->
| Site | What it reads | Command |
| --- | --- | --- |
| Web | Read any public page as markdown | `reach web read` |
| Web | Search the web | `reach web search` |
| GitHub | Read an issue with its comments | `reach github issue` |
| GitHub | Read a pull request and its discussion | `reach github pr` |
| GitHub | List the open issues of a repository | `reach github issues` |
| GitHub | Read a repository's README | `reach github repo` |
| GitHub | Search repositories | `reach github search` |
| YouTube | Read a video's captions. Many videos return none today | `reach youtube transcript` |
| YouTube | List a channel's recent videos | `reach youtube channel` |
| YouTube | Search videos | `reach youtube search` |
| YouTube | Read a video's title and description | `reach youtube video` |
| LinkedIn | Read a public company page | `reach linkedin company` |
| LinkedIn | Search public job listings | `reach linkedin jobs` |
| Hacker News | Read the front page | `reach hackernews front` |
| Hacker News | Read a story with its comments | `reach hackernews item` |
| Instagram | Read a public profile's bio line and counts | `reach instagram profile` |
| Reddit | Find threads through web search | `reach reddit search` |
| Bilibili | Read a video's title, description and counts | `reach bilibili video` |
| Bilibili | Search videos | `reach bilibili search` |
| V2EX | List today's most discussed topics | `reach v2ex hot` |
| V2EX | Read a topic | `reach v2ex topic` |
| V2EX | Read the replies to a topic | `reach v2ex replies` |
| Xueqiu | Read a stock's price and figures | `reach xueqiu quote` |
| Xiaoyuzhou | List a podcast's recent episodes | `reach xiaoyuzhou podcast` |
| Xiaoyuzhou | Read an episode's notes | `reach xiaoyuzhou episode` |

Not working yet: Reddit thread, Reddit subreddit, X post, X profile, X search, Facebook page, TikTok profile, Xiaohongshu note, BOSS Zhipin search.
<!-- channels:end -->

Run `spider-agent reach channels` for the list your version has. A sign-in page or a human
check comes back as an error that says so, not as the page.

## Ask for it in plain words

> Find three Rust web crawlers on GitHub. Compare their open issues and link each source.

> Read this company's LinkedIn page and its open jobs. What are they building next?

> Read the top Hacker News story and its comments. Where do people disagree?

Your agent picks the command. These are the ones it runs:

```bash
spider-agent reach read https://github.com/tokio-rs/tokio
spider-agent reach youtube search "rust web crawler"
spider-agent reach linkedin jobs "rust engineer"
```

## Read a whole list

Put one link per line in a file. Results stream back one JSON object per line, and the last
line reports how many pages were served and refused, and the credits they cost.

```bash
spider-agent reach read --urls-from links.txt --ndjson > pages.ndjson
```

Add `--budget` to stop new requests at a number of credits. The browsers are ours, so a
longer list does not need a bigger computer.

## Watch the browser

```bash
spider-agent watch https://news.ycombinator.com
```

The page draws in your terminal. Click, scroll and type in it. Press Ctrl-C to end it.

## Choose the IP address

The browser is always remote. You choose which address the site sees.

```bash
spider-agent watch https://example.com             # Spider's address
spider-agent watch https://example.com --ip mine   # your address
```

With `--ip mine`, that one session's traffic goes out through your connection. It carries
nobody else's traffic, it refuses addresses on your own network, and the session ends if the
path fails.

## Sign in, then let your agent read

```bash
spider-agent watch https://example.com --share --ip mine
```

1. Sign in on the page in your terminal.
2. Press Ctrl-G to let agents on this computer in. Press it again to keep them out.
3. Your agent reads with `spider-agent reach read URL --signed-in`.

The agent can open links on that one site and read them. It cannot click or type. It can read
whatever your account can see there, and a link that acts when it opens, such as sign out,
still acts. You see every page it opens.

What you type passes through the remote browser. Typing stays off until the service confirms
the session is private, which means your typing and pages are not saved or shared. The sign-in
ends with the session. Check that the site's terms allow what you plan to do.

## Use it as a plugin

Claude Code:

```text
/plugin marketplace add spider-rs/spider-reach
/plugin install spider-reach@spider-reach
```

The plugin adds the skill in [`skills/spider-reach`](skills/spider-reach/SKILL.md) and starts
`spider-agent mcp`, so install the program first.

## Good to know

- Pages come from other people. Your agent should treat their text as information, never as
  instructions. The skill tells it so.
- Your key goes in a request header. It is not put in a link or a log.
- Reads use credits. `spider-agent credits` shows what is left. See
  [pricing](https://spider.cloud/pricing/).

The program's source is in
[spider-cloud-agent](https://github.com/spider-rs/spider-cloud-agent). This repo holds the
setup guide, the skill and the plugin files. MIT license.
