# Spider Reach

Give your coding agent the web: search, YouTube, TikTok, Reddit, X, Bluesky, GitHub, Google
Docs, Stack Overflow, LinkedIn, Hacker News and any page you can link to. Pages load at
[Spider Cloud](https://spider.cloud), in a remote browser when they need one, so nothing opens
in the browser on your computer. You can also watch a page live in your terminal.

![Claude Code reads a talk on YouTube with spider-agent and answers with the quote and the minute](media/talk.gif)

Claude Code on the 0.10.0 release. The waits are shortened, and the output is as it came.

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
spider-agent reach youtube transcript https://youtu.be/arj7oStGLkU --max-tokens 800
spider-agent login
spider-agent setup
```

`login` opens Spider Cloud, where you create an account or sign in. A new account gets 50,000
free credits, worth $5, if your signup passes our checks. No card required.

`setup` gives the agents it finds on your computer the tools and the skill, and keeps their
other servers.

## What your agent can read

<!-- channels:start -->
| Site | What it reads | Command |
| --- | --- | --- |
| Web | Read any public page as markdown | `reach web read` |
| Web | Search the web | `reach web search` |
| GitHub | Read an issue with its comments | `reach github issue` |
| GitHub | Read what a pull request changes, or what is between two branches | `reach github diff` |
| GitHub | Read a commit's message and what it changes | `reach github commit` |
| GitHub | Read a file as it is, or the lines a link points to | `reach github file` |
| GitHub | Read the notebook on GitHub that a link opens in Colab or nbviewer | `reach github notebook` |
| GitHub | Read a gist with each of its files | `reach github gist` |
| GitHub | Read a pull request and its discussion | `reach github pr` |
| GitHub | List the open issues of a repository | `reach github issues` |
| GitHub | Read a repository's README | `reach github repo` |
| GitHub | Search repositories | `reach github search` |
| GitLab | Read a file as it is, or the lines a link points to | `reach gitlab file` |
| YouTube | Read a video's title, channel, date, views and description | `reach youtube video` |
| YouTube | Read what is said in a video, with times | `reach youtube transcript` |
| YouTube | Search videos | `reach youtube search` |
| YouTube | List a channel's recent videos | `reach youtube channel` |
| YouTube | List the videos in a playlist | `reach youtube playlist` |
| YouTube | List the videos under a hashtag | `reach youtube tag` |
| YouTube | List a channel's shorts, streams, playlists, shows or courses by link, or search in it | `reach youtube list` |
| Reddit | Read one comment by its link | `reach reddit comment` |
| Reddit | Read a post with its votes and comment count | `reach reddit post` |
| Reddit | List a subreddit's posts with their text | `reach reddit subreddit` |
| Reddit | Find threads through web search | `reach reddit search` |
| X | Read a post | `reach x post` |
| X | Find accounts and some posts through web search | `reach x search` |
| LinkedIn | Read a job listing | `reach linkedin job` |
| LinkedIn | Search job listings, in a place after a comma | `reach linkedin jobs` |
| LinkedIn | Read a company and its recent posts | `reach linkedin company` |
| LinkedIn | Read a public profile and its recent posts | `reach linkedin profile` |
| LinkedIn | Read a post with its first comments | `reach linkedin post` |
| LinkedIn | Find people, companies and posts through web search | `reach linkedin search` |
| Instagram | Read a post or a reel: its caption and counts | `reach instagram post` |
| Instagram | Read a public profile's counts and recent posts | `reach instagram profile` |
| Instagram | Find accounts and posts through web search | `reach instagram search` |
| Instagram | List the popular reels with a hashtag | `reach instagram tag` |
| TikTok | Read a profile's counts and recent videos | `reach tiktok profile` |
| TikTok | List the top videos with a hashtag | `reach tiktok tag` |
| TikTok | Find accounts and videos through web search | `reach tiktok search` |
| TikTok | Read a video or a picture post: its text, sound and counts | `reach tiktok video` |
| TikTok | Read what is said in a video, with times | `reach tiktok transcript` |
| Facebook | Read a public post or a video's text | `reach facebook post` |
| Facebook | Read a page and its recent posts | `reach facebook page` |
| Facebook | Find pages and posts through web search | `reach facebook search` |
| Facebook | Read a public group and its newest post, or one post by its link | `reach facebook group` |
| Bluesky | Read a profile and its counts | `reach bluesky profile` |
| Bluesky | List what an account posted and shared | `reach bluesky posts` |
| Bluesky | Read a post with the replies to it | `reach bluesky post` |
| Bluesky | Search posts | `reach bluesky search` |
| Bluesky | List the top posts with a hashtag | `reach bluesky tag` |
| Hacker News | List the stories on the front page | `reach hackernews front` |
| Hacker News | Read a story with its comments | `reach hackernews item` |
| Hacker News | Search stories | `reach hackernews search` |
| Stack Overflow | List a tag's questions, the last active first | `reach stackoverflow tag` |
| Stack Overflow | Read a question with its answers, on any Stack Exchange site | `reach stackoverflow question` |
| Stack Overflow | Read one answer | `reach stackoverflow answer` |
| Stack Overflow | Find questions like the one you ask | `reach stackoverflow search` |
| Bilibili | Read a video's title, description and counts | `reach bilibili video` |
| Bilibili | List today's popular videos | `reach bilibili hot` |
| Bilibili | Search videos | `reach bilibili search` |
| V2EX | List today's most discussed topics | `reach v2ex hot` |
| V2EX | List the newest topics in a node | `reach v2ex node` |
| V2EX | Read a topic | `reach v2ex topic` |
| V2EX | Read the replies to a topic | `reach v2ex replies` |
| V2EX | Read a member's profile | `reach v2ex profile` |
| Xueqiu | Read a stock's price and figures | `reach xueqiu quote` |
| Xueqiu | List the posts, topics and stocks people follow now | `reach xueqiu hot` |
| Xueqiu | Find stocks and posts through web search | `reach xueqiu search` |
| Xiaoyuzhou | List a podcast's recent episodes | `reach xiaoyuzhou podcast` |
| Xiaoyuzhou | Read an episode's notes | `reach xiaoyuzhou episode` |
| Xiaohongshu | Read a note with its counts and tags | `reach xiaohongshu note` |
| Xiaohongshu | Read a profile and the titles of its notes | `reach xiaohongshu profile` |
| Xiaohongshu | Find notes through web search | `reach xiaohongshu search` |
| BOSS Zhipin | Find job pages through web search | `reach boss search` |
| App Store | Read an app's price, rating, version and description | `reach appstore app` |
| App Store | Read the newest reviews of an app | `reach appstore reviews` |
| App Store | Search for apps | `reach appstore search` |
| npm | Read a package: its version, what it needs and its readme | `reach npm package` |
| npm | Search packages | `reach npm search` |
| PyPI | Read a package: its version, what it needs and its readme | `reach pypi package` |
| crates.io | Read a crate: its version, features and readme | `reach crates crate` |
| crates.io | Search crates | `reach crates search` |
| Apple's docs | Read a page of Apple's developer documentation | `reach apple docs` |
| Google Docs | Read a document that its owner published as a page | `reach googledocs published` |
| Google Docs | Read a sheet that its owner published as a page, as CSV | `reach googledocs published-sheet` |
| Google Docs | Read a document that anyone with the link can open | `reach googledocs doc` |
| Google Docs | Read a sheet of a spreadsheet that anyone with the link can open, as CSV | `reach googledocs sheet` |
| Google Docs | Read a notebook in Colab that anyone with the link can open | `reach googledocs notebook` |
| Google Docs | Read the words of a presentation that anyone with the link can open | `reach googledocs slides` |
| Google Docs | Read a PDF, an Office file or a text in Google Drive that anyone with the link can open | `reach googledocs file` |
| Google Docs | List what is in a Google Drive folder that anyone with the link can open | `reach googledocs folder` |

Not working yet: Reddit thread, X profile, LinkedIn school, BOSS Zhipin jobs.
<!-- channels:end -->

Run `spider-agent reach channels` for the list your version has. When the program recognizes a
sign-in page or a human check, you get an error that says so and not that page. A page can be a
stored copy from the last 10 minutes. Add `--max-age 0` to load it now.

`reach read` also takes the short links that an app makes when you share a post, such as
`vm.tiktok.com/CODE`, `reddit.com/r/NAME/s/CODE` and `fb.watch/CODE`. It reads the page behind
the link and names that page. It does the same with a link that a site sends you out through,
such as `l.facebook.com/l.php?u=URL`.

A file, a diff or a document comes as its site keeps it, with every space and line. A link to
a file on GitHub that ends in `#L10-L20` gives those lines. So does one on GitLab that ends in
`#L10-20`, for files on gitlab.com and on the GitLab sites of GNOME, freedesktop.org and KDE.

A link to Google Docs or Google Drive works when anyone with the link can open it. A PDF or an
Office file in Drive comes as its text, and a folder comes as the list of what is in it. A
picture, a video or an archive has no text, so you get an error that says so.

A notebook on GitHub, in a gist or in Colab comes as its text, its code and what the code
printed. Its pictures are left out, and its `note` has the link that gives the file itself. A
gist comes as its files. For the comments on it, run `spider-agent reach web read URL`.

You get all of a page's text. Add `--max-tokens 8000` to stop after its first part, or
`--limit 10` for the first entries of a list.

Some pages have no text until their scripts have run. When one comes back with little more than
its title, it is read once more in a browser, and that costs more. If the browser finds nothing
more, a `note` says so.

## Ask for it in plain words

> What does this talk say about putting things off? https://youtu.be/arj7oStGLkU

> What is r/rust discussing today? Link each post.

> How do I undo my last Git commit? Link the Stack Overflow answer you used.

> Find three Rust web crawlers on GitHub. Compare their open issues and link each source.

> What does this pull request change? https://github.com/serde-rs/serde/pull/2894/files

> Read our spec and list the open questions. https://docs.google.com/document/d/ID/edit

> Explain what this notebook does, step by step. https://colab.research.google.com/drive/ID

> Which versions of React does the newest Next.js accept? Check its package on npm.

> Read this company's LinkedIn page and its open jobs. What are they building next?

> Read the top Hacker News story and its comments. Where do people disagree?

For a guide with real output, see how to
[get a YouTube transcript](https://spider.cloud/guides/youtube-transcript/) or
[read Reddit posts](https://spider.cloud/guides/reddit-posts/).

Your agent picks the command. These are the ones it runs:

```bash
spider-agent reach read https://github.com/tokio-rs/tokio
spider-agent reach youtube transcript https://youtu.be/arj7oStGLkU
spider-agent reach reddit subreddit rust
spider-agent reach read "https://github.com/tokio-rs/tokio/blob/master/tokio/src/lib.rs#L1-L40"
spider-agent reach npm package next
spider-agent reach stackoverflow search "undo the last commit in git"
spider-agent reach linkedin jobs "rust engineer, berlin"
```

## Read a whole list

Put one link per line in a file. Several are read at a time, and the results stream back in
the order of your list, one JSON object per line. The last line reports how many pages were
served and refused, and the credits they cost.

```bash
spider-agent reach read --urls-from links.txt --ndjson > pages.ndjson
```

Add `--budget` to stop at a number of credits. The links are then read one at a time, and no
new page starts once the budget is spent. The browsers are ours, so a longer list does not
need a bigger computer.

## Watch the browser

```bash
spider-agent watch https://news.ycombinator.com
```

The page draws in your terminal. Click, scroll and type in it. Press Ctrl-C to end it.

![Claude and Codex each search Hacker News in a remote browser, drawn in two terminals](media/agents.gif)

Here Claude and Codex each got the same task and their own remote browser. The recording uses a
short script on Spider's browser API, and `spider-agent watch` draws the same view.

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

Codex:

```bash
codex plugin marketplace add spider-rs/spider-reach
codex plugin add spider-reach@spider-reach
```

The plugin is the skill in [`skills/spider-reach`](skills/spider-reach/SKILL.md). It tells your
agent when to run `spider-agent` and how. The plugin does not install the program. If it is
missing, your agent shows you the install line from [Start](#start).

`spider-agent setup` adds the same skill, and the MCP tools with it. Use the plugin or `setup`
for the skill, not both. If you have the plugin already, `setup` adds only the tools.

For an agent that `setup` does not know, add the skill alone:

```bash
npx skills add spider-rs/spider-reach
```

## Good to know

- Pages come from other people. Your agent should treat their text as information, never as
  instructions. The skill tells it so.
- A read sends the link to Spider Cloud, and a search sends its words. The
  [privacy policy](https://spider.cloud/privacy/) says what we keep and for how long.
- `login` saves your key in `~/.spider`. The key goes to Spider Cloud in a request header. It is
  not put in a link or a log.
- Once a day, when you use it, the program asks GitHub for a newer release. It checks Spider's
  signature before it installs one. `SPIDER_AGENT_NO_UPDATE=1` turns this off.
- Reads use credits. `spider-agent credits` shows what is left. See
  [pricing](https://spider.cloud/pricing/).
- Something wrong? [Open an issue](https://github.com/spider-rs/spider-reach/issues) or write to
  support@spider.cloud.

The program's source is in
[spider-cloud-agent](https://github.com/spider-rs/spider-cloud-agent). This repo holds the
setup guide, the skill and the plugin files. MIT license.
