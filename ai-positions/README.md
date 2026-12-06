# Find AI research internships on X

Researchers at AI labs often announce their internships on X themselves, sometimes with no link at all. This folder has the searches I run every night to catch them, a prompt that checks each one against your profile, and a checklist for reading a listing fast.

## Option 1, scroll it yourself (free)

Search X with these, sorted by Latest, and change the topics to your own area:

```text
("research intern" OR "student researcher" OR predoc OR residency) 2027 (agents OR evals OR LLM) -filter:replies
(hiring OR recruiting) (intern OR "student researcher") ("reinforcement learning" OR "world model" OR "post-training" OR "AI safety") -filter:replies
from:WalnutJobs
```

The last one is an account that posts a daily roundup of who is hiring at AI labs.

## Option 2, let your agent do it (about $0.10 a run)

1. Get an xAI API key at [console.x.ai](https://console.x.ai). The X search is billed per post it reads, and a run reads about 17 posts, so it comes out to about $0.10.
2. Run the script, which prints every post that announces an open position:

   ```bash
   export XAI_API_KEY=your_key
   python3 find_positions.py --days 2
   ```

3. Paste the output and the prompt below into whatever agent or chatbot you use, with your own details filled in.

If you use an agent that can run code and schedule tasks (Claude Code, Muse, Dot, Claude Duet and so on), just give it this README and your key and ask it to run it every night and send you the results.

### The system prompt

```text
You screen research job posts for this person:
[your degree and graduation date, what you will be doing next year,
your work authorization, the months you are free, your research topics]

For each opening in the posts below (a roundup post can hold several, judge each role separately):
1. Fit: high if it matches my research topics, medium for nearby ML research,
   drop it if it is not a research role or is unrelated.
2. Eligibility: open the linked listing and quote its eligibility sentence word for word.
   Drop roles I can't apply to (degree level, graduation window, country, work authorization).
   If no rule is stated, keep it and say "not stated".
3. Skip posts from people looking for a job themselves.

Reply with a list, best fit first: org, role, location, deadline, fit,
the eligibility quote, one line on why, and the link.

Posts:
[paste the script output here]
```

## Reading a listing in 30 seconds

Before you write a single word, check these, in this order:

1. **Degree.** "Currently pursuing a PhD" means a master's student can't apply, even if everything else fits.
2. **Graduation window.** Many internships require you to still be a student after the internship, for example graduating in Fall 2027 or later.
3. **Work authorization.** Look for "must be authorized to work in" and whether they sponsor visas or CPT.
4. **Dates and location.** Start month, length, and whether it's onsite.
5. **Deadline.** Most are rolling, so earlier is better.

If a listing fails one of these, move on. If a post has no link, reply to it or check the lab's careers page for the same title.

## Tips

- Reply or DM when the post invites it. A short note with one line on your most related project and a link to your CV works better than a long message.
- Researchers going to a conference often post "we're hiring interns, come find me". Those are the easiest conversations to start.
- Save the ones you apply to in a tracker ([mine is here](../application-tracker/)).
