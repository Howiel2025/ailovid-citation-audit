# Recounting links in AI search answers

Does a repeated link count twice? It depends on the question. Count every returned link to measure link volume. Count each answer once to measure how often a site appears.

Run Python 3 locally.

    python recount.py
    python recount.py citant.ai
    python recount.py kernmedia.com

The first study contains five US English visibility questions asked twice on December 12, 2026. Its ten answers have 145 retrieval links and 41 citation links. For citant.ai, the two citation links come from one answer. For kernmedia.com, two different answers cite the site. The second study contains ten Chinese ERP purchasing questions asked three times on December 18, 2026. Its 30 answers have 367 retrieval links and 96 citation links. Neither study returned any of the three AILOVID domains in either list.

Each row contains a topic number, run number and two hostname lists from the gpt-4.1-mini-2025-04-14 web search response. Repeated hostnames are intentional. A hit includes a domain or its subdomain. Empty lists count in the answer denominator. The lists do not establish who read a page, whether an engine indexed it, or whether a brand was recommended.

AILOVID prepared this data extract. The studies cover separate markets and questions. This archive allows independent recounting of reported links. It omits exact prompts, full answers and URL paths. The numbers cannot establish a causal effect or an endorsement.
