# The One Reply That Ends Any Group-Chat Argument

[![competition](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/chuen4802-rgb/oneliner-group-chat-reply-313/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/chuen4802-rgb/oneliner-group-chat-reply-313/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

A single reply, thirteen words long, for the moment a group chat stops
deciding anything and starts auditioning for future blame:

> Nobody’s changing their mind — we’re just auditioning for who gets blamed later.

It works for a family holiday-planning fight and for any group-chat debate
because it names what is really happening: nobody is being persuaded anymore,
so continuing only assigns responsibility for the mess. Naming that, dryly,
gives everyone a face-saving reason to stop.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates that the entry
is a single non-empty line of at most 25 words, creates `/output` if needed,
and writes the reply to `/output/entry.txt`.
