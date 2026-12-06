#!/usr/bin/env python3
# searches X for AI research internships posted in the last few days and prints them as JSON
# needs an xAI API key (console.x.ai): put XAI_API_KEY=... in a .env file next to this script, or export it
# usage: python3 find_positions.py [--days 2]
import argparse, datetime, json, os, re, sys, urllib.request

MODEL = "grok-4.20-0309-non-reasoning"
LIMITS = [8, 6, 3]  # posts per query, about $0.005 a post, so a run is about $0.10

ROLE = '("student researcher" OR "research intern" OR "research interns" OR "research internship" OR "PhD intern" OR predoc OR "pre-doctoral" OR residency OR "visiting researcher")'
QUERIES = [
    # change the topics in this line to your own research area
    ROLE + ' (2027 OR summer OR fall) (agent OR agents OR eval OR evals OR benchmark OR LLM) since:{since} -filter:replies',
    '(hiring OR "looking for" OR recruiting) (intern OR interns OR "student researcher" OR predoc) ("world model" OR "reinforcement learning" OR RL OR "AI safety" OR alignment OR interpretability OR "post-training") since:{since} -filter:replies',
    # an account that posts daily roundups of who is hiring
    'from:WalnutJobs since:{since}',
]


def load_env():
    # reads KEY=value lines from a .env next to this script, without overriding the shell
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(p):
        for line in open(p):
            k, _, v = line.strip().partition("=")
            if k and not k.startswith("#") and v:
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=2)
    a = ap.parse_args()
    load_env()
    key = os.environ.get("XAI_API_KEY") or sys.exit("put XAI_API_KEY=... in a .env file next to this script first")
    since = (datetime.date.today() - datetime.timedelta(days=a.days)).isoformat()
    qs = "\n".join(f"{i + 1}. (limit {n}) {q.format(since=since)}" for i, (q, n) in enumerate(zip(QUERIES, LIMITS)))
    prompt = ("Call x_keyword_search once for each query below, with exactly the limit given and mode Latest, and nothing else. "
              "Then output ONLY a JSON array with every returned post that announces an open position, including roundup posts "
              "(skip people announcing they got an internship): "
              '{"url": "https://x.com/<handle>/status/<id>", "text": "full post text"}.\n' + qs)
    body = {"model": MODEL, "tools": [{"type": "x_search"}], "max_tool_calls": len(QUERIES),
            "input": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request("https://api.x.ai/v1/responses", json.dumps(body).encode(),
                                 {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
    text = "".join(c.get("text", "") for o in d.get("output", []) if o.get("type") == "message"
                   for c in o.get("content", []) if c.get("type") == "output_text")
    m = re.search(r"\[.*\]", text, re.S)
    posts = json.loads(m.group(0)) if m else []
    print(json.dumps(posts, indent=1))
    cost = d.get("usage", {}).get("cost_in_usd_ticks", 0) / 1e10
    print(f"{len(posts)} posts, cost ${cost:.2f}", file=sys.stderr)


if __name__ == "__main__":
    main()
