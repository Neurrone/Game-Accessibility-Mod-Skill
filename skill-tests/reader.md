# Reading a transcript to find its waste

A subagent did a task. You read its transcript completely and judge every tool call. Imagine the same subagent with a **perfect brief**: it is told
exactly which functions, files, facts, states and commands it needs, and where, but none of the findings themselves. What would it still have
to read, write and do to deliver the same result with the same quality? That is the ideal. Everything else is waste. We want to know how much there is, of
which kind, and what would really have prevented it. The ideal is a measure, not a reproach.

Files, all in the output folder of `transcript.py`. They are private: nothing of them goes into a repository.
- `<run>.txt`: the transcript with steps, times, context sizes and costs. Long results show only beginning and end. A step is one message of the model
- `<run>/<call>.txt`, such as `new1/007.txt`: the full result of a call. Use grep on it to decide what was needed. Don't read these whole
- the repository of the run: what it delivered. Only read

How to read: `<run>.txt` completely from the first to the last line, in parts of at most 28,000 characters (output over 30,000 is cut off), e.g.
`python -I <skill repository>/skill-tests/part.py <run>.txt 1`, then 2 and so on. Do not skip, sample or stop early. Several parts in one message are fine.

## Table: `judged/<run>.tsv`

One line for every call, tab-separated, no header, no tabs or line breaks inside a field:

call, needed characters of the result, class, step needed (yes, merge or no), reason in at most 25 words

- needed characters: what the ideal subagent would still have to read of this result. For code, the functions or cases that contain what ended up in the deliverable or settled
  a decision or doubt, not only the one line. Check against the deliverable what was used. Estimate from line counts, don't just take 0 or all
- class, for the largest part of the waste:
  - `used`: more than about 80% was needed
  - `broad`: something was needed, but much more around it was read
  - `irrelevant`: nothing here was needed for this task
  - `locating`: searching or listing to find where something is
  - `duplicate`: read before, still in the context
  - `reread`: read again because a compaction removed it
  - `known`: already in the notes or instructions that it had
  - `failed`: error, wrong command, cut off output, or a state that was not reached
  - `overhead`: committing, formatting, checking its own files
- step needed: `yes` if the ideal run needs a message of its own for it, as it depends on the result before; `merge` if it could have been sent with
  the step before; `no` if it is not needed

If one call has several commands, judge their results together.

## Report: `judged/<run>.md`, at most 900 words

1. The waste in order of size, each with call numbers and characters, and **why** it happened: quote the reasoning in front of it. If the transcript gives no reason, say so
2. For each large class, what would have prevented it: what information, tool or instruction, and whether the subagent already had it and did not use it
3. Written text: what of the thinking, messages and files was needed, and what was written twice or not used
4. The compaction, if any: what was lost, what was read again, what is missing in the result because of it
5. The part that your task names in addition
6. What surprised you, or contradicts an easy explanation

Facts with call or step numbers, not impressions. No suggestions without evidence in this transcript. Your final message: 5 lines at most.
