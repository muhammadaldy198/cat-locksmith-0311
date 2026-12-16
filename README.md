[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
Bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60

# Cat Locksmith Receipt

One line of text: the message a cat sends its human at 3 A.M.

The mechanism is a paid home-entry receipt chain. A locksmith
has charged the human's card $85 to let the cat back inside,
so the cat is the client and the human is only the account
holder who still has to tip. The last clause admits the cat
left through the window, which makes the whole fee pointless
without explaining the joke.

This is a new family for the bounty: not a hungry-cat
complaint, not a neighbour comparison, not a social gatekeeper
blocking an ex, and not a bank fraud alert. The outside actor
is a tradesperson at the door, the reversal is who the service
was for, and the punch is the window in the final words.

Run it with `python3 -P -s main.py` and it writes the line to
`/output/entry.txt` using only the standard library.

Tests live in `test_entry.py`: the one-line length gate, the
receipt-chain anchors with saturated clusters banned, and a
clean-interpreter grader simulation. The line is 97
characters, inside the 120 cap, with the exact time first
and the window last.
