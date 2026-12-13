# Reviewing data.csv

Rows marked `generated` in the `source` column were written by Claude (an AI). Rows marked `seed` came from the lesson 1 demo. Change or delete anything that does not sound like a real trader.

## Labelling rules used
- **sale:** the trader has sold goods or a service, including on credit or with a deposit.
- **expense:** the trader has paid money out, including stock, rent, transport, dues, debts and refunds.
- **other:** greetings, questions, plans, things that did not happen, and complaints.

## Judgement calls to check
- A customer paying an old debt is labelled **sale**.
- A credit sale with no money yet is labelled **sale**.
- A plan ("I wan buy fuel later") is labelled **other**.
- A refund to a customer is labelled **expense**.
- A request to the app ("show me my expenses") is labelled **other**.

Whatever you decide, apply it to every similar row.

## Review checklist
- [ ] The Pidgin sounds natural
- [ ] Each label follows the rules above
- [ ] Messages are not too alike
- [ ] You added some of your own, or some from real traders without private details
