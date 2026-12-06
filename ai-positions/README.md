# Find AI research internships on X

Researchers at AI labs often announce their internships on X themselves, sometimes with no link at all.

## Option 1, scroll it yourself (free)

Search X with these (sorted by Latest) and change the topics to your own area:

```text
("research intern" OR "student researcher" OR predoc OR residency) 2027 (agents OR evals OR LLM) -filter:replies
(hiring OR recruiting) (intern OR "student researcher") ("reinforcement learning" OR "world model" OR "post-training" OR "AI safety") -filter:replies
from:WalnutJobs
```

The last one is an account that posts a daily roundup of who is hiring at AI labs.

## Option 2, let your agent do it (about $0.10 a run)

1. Get an xAI API key at [console.x.ai](https://console.x.ai). The X search is billed per post it reads and a run reads about 17 posts, so it comes out to about $0.10.
2. Send this to whatever agent you use (Claude Code, Muse, Dot, Claude Duet and so on):

   ```text
   Set up the script and system prompt at
   https://github.com/matheusmaldaner/grad-resources/tree/main/ai-positions
   to run every night and send me the openings that fit.
   If this is the first time running it, ask me for anything missing.
   Have me put my xAI API key in a .env file myself
   (XAI_API_KEY=my_key) and load it from there.
   Never ask me to paste the key into this chat.
   ```

Or run it yourself. Put `XAI_API_KEY=your_key` in a `.env` file next to the script (it is gitignored) and run `python3 find_positions.py --days 2`, then give the output to a chatbot with the system prompt below.

### The system prompt

```text
You screen research job posts for this person:
[your degree and graduation date,
what you will be doing next year, your work authorization,
the months you are free, your research topics]

I will send you posts from X. For each opening in them
(a roundup post can hold several, judge each role separately):
1. Fit: high if it matches my research topics,
   medium for nearby ML research,
   drop it if it is not a research role or is unrelated.
2. Eligibility: open the linked listing and quote
   its eligibility sentence word for word.
   Drop roles I can't apply to (degree level,
   graduation window, country, work authorization).
   If no rule is stated, keep it and say "not stated".
3. Skip posts from people looking for a job themselves.

Reply with a list, best fit first: org, role, location,
deadline, fit, the eligibility quote, one line on why
and the link.
```

## Tips

- Reply or DM with one line on your closest project and your CV.
- If they're at a conference, find them at their booth or poster.
- Track what you apply to ([my tracker](../application-tracker/)).
