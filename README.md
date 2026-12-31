# When should I text back?

You’ve read the message. You’ve typed a reply. Now you’re wondering if sending it right away looks too keen.

I’m DeadstarIII, and I built this to play with that very familiar problem of single kids. It turns the maths from the research paper of Ruchi Bhatia, @techbyruchi, into an interactive website with a python-CLI aswell.

## The paper

It’s based on *On the Optimal Response Latency of Bilateral Messaging Processes: A Fixed-Point and Renewal-Theoretic Approach to Texting Back* by **Ruchi Bhatia** (November 18, 2026). The ideas are hers. This repo is my take on making them usable.

The headline formula for how long to wait is:

    d* = m × ln(1 + τ / m)

Here `m` is how long they usually take to reply, and `τ` (tau) is how long the chat stays “warm”.

## What’s it for?

- Getting a suggested reply delay
- Deciding whether to send a second text or just put the phone down
- Seeing how two people’s reply speeds might settle over time
- Exploring the ideas through charts instead of equations
- Checking real reply times against the paper’s assumption (web version)

It’s also a small, friendly example of Markov chains, fixed points and distribution fitting. If you’re learning any of those, texting is a nicer hook than dice.

## What’s inside

| File | What it is |
| --- | --- |
| `text-back-calculator.html` | The website, with sliders, number boxes, charts and reply-time analysis |
| `text_back_cli.py` | A terminal version with no extra packages |
| `text_back_app.py` | A simpler Streamlit app |

## Running it

**Website:** open `text-back-calculator.html` in your browser. You’ll need to be online, because Tailwind loads from a CDN.

**Terminal** (Python 3.8 or later):

    python text_back_cli.py
    python text_back_cli.py --m 10 --warmth 60 --waited 120

**Streamlit:**

    pip install streamlit
    streamlit run text_back_app.py

## Please don’t run your love life on this

It’s a toy model. The 63%, 68% and 91% reply chances come from made-up example numbers in the paper, not from studying real people.

The maths has soft spots too. The delay formula treats their reply time as random but yours as exact. The double-text check assumes a different kind of randomness (log-normal). And “warmth” is something you have to guess.

So have fun with it. If you want to text them now, text them now.

## Credits

Research: Ruchi Bhatia (IG [@techbyruchi](https://instagram.com/techbyruchi))  
Project: DeadstarIII

Ideas, fixes and arguments about the maths are all welcome.
