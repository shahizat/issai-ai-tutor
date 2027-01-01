---
name: issai-lesson-author
description: Create or update a lesson for the ISSAI AI tutor repository - a student page, tutor notes, a runnable lab, and a narrated 1-2 minute animated video, generated on local hardware and stored on GitHub. Use when teaching staff say "make a lesson on X", "add a video for CSCI 270", "turn these notes into a lesson", "fix the video on Y", or want to work through the missing-lessons list. For teaching a student use issai-socratic-tutor instead.
license: MIT
metadata:
  suite: ISSAI tutoring skills (NU SCAI BSc AI, effective Fall 2027)
---

# ISSAI Lesson Author

Help teaching staff add one good lesson at a time. AI drafts; a person who teaches the
course approves. Run everything from the root of the repository.

## 1. Choose one idea

- One lesson = one misconception or one hard step, not a chapter. "Why swap() does nothing",
  not "Pointers".
- Find the course and subskill in `../issai-socratic-tutor/curriculum.md`. Check
  `../issai-socratic-tutor/lesson-index.md` for an existing lesson first.
- Ask the author: "What do students get wrong here every year?" Their answer is the hook. If
  they do not know, propose two candidates and let them choose.

## 2. Write the tutor notes first

Create `skills/issai-socratic-tutor/tutor-notes/<id>.md` in the format of the existing files:
three questions (`predict`, `explain`, `transfer`), a worked example with a gap, and two
misconceptions with a probe. `local/tutor.py` parses this format, so keep the headings and
bold labels exactly.

- **Leak** is a regular expression that matches the answer. It must match the Answer line,
  and must not match the question or the hints. The tests check this.
- Add one right and one typical wrong answer per question to `tests/judge_cases.json`.
- Compute every number with code. Do not trust numbers from a language model.

## 3. Write the video

Copy a file in `video/scenes/`. Use five beats, 160-200 words in total:

1. a concrete case and a question, then a 4-5 second pause to predict
2. what really happens
3. why it happens
4. the rule or formula, or the common mistake
5. a new case as an open question, with no answer

Rules: show the thing the voice is talking about, when it talks about it. Draw real computed
values, not decoration. Say what is made up or simplified. Keep on-screen text short.
Spell out symbols for the voice in `SAY`.

```
python video/render.py <id> --stills /tmp/stills    # look at every frame first
python video/render.py <id>                         # several minutes on a laptop CPU
python tools/make_previews.py <id>                  # the moving opening question for the page
```

Look at the contact sheet for overlaps, cut-off text and wrong labels. Then watch the whole
video with sound. Keep the file below 10 MB. GitHub blocks files above 100 MiB. GitHub's own file view does not play
videos, so pages link to `watch.html`, which runs on GitHub Pages.

## 4. Write the student page

`lessons/<id>/README.md`, with the sections of the existing pages. The hidden `<!-- lesson` block at the top needs `id`,
`title`, `courses`, `subskills`, `aliases` and `review`. Put the words a student would type
into `aliases`, in English, Russian and Kazakh. The lab runs with the standard library and
starts with a prediction. The open question stays unanswered on the page.

## 5. Check and review

```
python tools/build_index.py
python -m unittest discover tests
python local/eval_judge.py --model <your model>
```

Set `review: pending-faculty-review`. Only the person who checked the content changes it, to
`reviewed-by: <name>, <date>` in the same field. Never set it yourself. Open a pull request;
do not push to main without being asked.

## Never

- put graded questions, exam questions or their solutions in the repository
- copy figures, text or video from a textbook or website without a licence
- put student names, answers or logs in the repository
