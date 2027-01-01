# ISSAI AI Tutor

AI skills and short video lessons for the **BSc in Artificial Intelligence** at Nazarbayev University. The tutor asks before it tells. When a student is stuck, it sends the right lesson from this repository.

[![Bayes' rule lesson](lessons/bayes-rule/preview.gif)](lessons/bayes-rule/README.md)

**Status: pilot.** 12 lessons, drafted with AI and waiting for faculty review. The course catalog covers 40 course entries, and the tutor can teach all of them, but only these 12 topics and MATH 273 have videos.

| Lesson | Courses |
|---|---|
| [AI agents: plan, act, observe, recover](lessons/agent-loop/README.md) | SCAI 401 |
| [A* search: a hint about the goal](lessons/astar-search/README.md) | CSCI 390 |
| [Attention: a weighted look at every word](lessons/attention/README.md) | CSCI 494, CSCI 393, CSCI 496 |
| [Bayes' rule: why base rates matter](lessons/bayes-rule/README.md) | MATH 321, CSCI 390 |
| [Convolution: one small detector, everywhere](lessons/convolution/README.md) | CSCI 494, SCAI 305 |
| [The derivative as a limit](lessons/derivative-limit/README.md) | MATH 161 |
| [Diffusion models: learning to remove noise](lessons/diffusion/README.md) | CSCI 496 |
| [Eigenvectors: directions that survive](lessons/eigenvectors/README.md) | MATH 273 |
| [Gradient descent: choosing the step size](lessons/gradient-descent/README.md) | CSCI 494, CSCI 447 |
| [Hash tables: when O(1) breaks](lessons/hash-tables/README.md) | CSCI 152, CSCI 270 |
| [Overfitting: when zero error is bad news](lessons/overfitting/README.md) | CSCI 447, CSCI 494, SCAI 220 |
| [Pointers: why swap() does nothing](lessons/pointers/README.md) | CSCI 151 |

## Short videos for a whole course

[MATH 273 Linear Algebra with Applications](topics/math-273/README.md) is the first course with a page and a narrated video of about one minute for **every** topic. The videos are simpler than the animated lessons above: question, hint, key idea, example, common trap, open question. They are stored in [GitHub Releases](https://github.com/shahizat/issai-ai-tutor/releases/tag/videos-v1). The course also has ten **worked examples**: full calculations, line by line, with pauses to think. The tutor sends one when a student is still stuck on a calculation. The other courses follow after this one is checked.

To change one, edit `content/math-273.txt` (or `content/worked/math-273.txt` for a worked example), delete the old mp4 in `videos/`, and run `python tools/build_topics.py && python video/topics.py math-273`. Then upload it with `gh release upload videos-v1 videos/<file>.mp4 --clobber`.

## What happens when a student is stuck

```mermaid
flowchart LR
  A["Question:<br/>predict, and say how sure you are"] -->|right| N[Next, harder question]
  A -->|"I don't know"| H["Socratic hint<br/>+ lesson link + video link"]
  A -->|wrong| C["Find the weak step<br/>in your own answer"] -->|still wrong| H
  H -->|right| R[Asked again later, without help]
  H -->|still stuck| S[A smaller case] --> W[Similar example with a gap] --> E[Direct explanation] --> R
```

Students can always say "send the lesson" or "just tell me". The tutor does as they ask, and brings the idea back later. All the rules are in [friction-ladder.md](skills/issai-socratic-tutor/friction-ladder.md).

## Use it

**In Claude, Codex or Kimi.** Install once. After that, when you say "I don't know", the tutor sends a hint with a GitHub lesson link and a video link. The videos open in the browser.

Download [issai-socratic-tutor.zip](https://github.com/shahizat/issai-ai-tutor/releases/download/skills-v1/issai-socratic-tutor.zip), then:

| App | How to install |
|---|---|
| Claude, desktop or web | **Customize > Skills** (or **Plugins**) > **Add** > upload the zip, then turn the skill on ([Claude guide](https://claude.com/docs/skills/how-to)) |
| Kimi Work, desktop | upload the zip as a skill ([Kimi guide](https://www.kimi.ai/features/skills)) |
| Codex | unzip into `~/.agents/skills/`, and restart Codex if the skill does not appear ([Codex guide](https://learn.chatgpt.com/docs/build-skills)) |
| Kimi Code | unzip into `~/.agents/skills/` and start a new session ([Kimi Code guide](https://moonshotai.github.io/kimi-code/en/customization/skills)) |
| Claude Code | unzip into `~/.claude/skills/` |

Then say "tutor me on MATH 273". For all four skills, clone the repository and copy the `skills/issai-*` folders to the same place. Keep them together, since they share files.

| Skill | For |
|---|---|
| [issai-socratic-tutor](skills/issai-socratic-tutor/SKILL.md) | learning a topic or a course by questions |
| [issai-exam-drill](skills/issai-exam-drill/SKILL.md) | quizzes, mock exams, a mistakes log |
| [issai-project-coach](skills/issai-project-coach/SKILL.md) | research methods and the senior project |
| [issai-lesson-author](skills/issai-lesson-author/SKILL.md) | teaching staff who add lessons and videos |

**With a model on your own computer.** Nothing leaves the machine, and after the setup it works offline. You need Python 3.9+ and [Ollama](https://ollama.com):

```
ollama pull qwen3.5:4b
python local/tutor.py "I don't understand Bayes' rule"
```

It also works with llama.cpp, vLLM or a lab server: `--url http://server:8000/v1 --model <name>`. Here the **code** runs the ladder, picks the links and holds back answers. The model only marks answers and words one follow-up question.

`--lang Russian` or `--lang Kazakh` translates the tutor's messages with the same model. We have not checked the quality of these translations.

## Why it works this way

- **Answers on demand can hurt learning.** In a field experiment with about a thousand high-school students, [access to a plain GPT-4 chat](https://www.pnas.org/doi/full/10.1073/pnas.2422633122) raised practice scores by 48%, but those students then scored 17% lower on an exam without it. A version with teacher-written hints largely removed the harm. It did not beat the control group on the exam.
- **Trying first helps understanding.** A [meta-analysis of 53 studies](https://doi.org/10.3929/ethz-b-000490417) found a moderate benefit (g = 0.36) when students work on a problem before instruction. The benefit was for concepts and transfer, not for routine procedures.
- **Short videos hold attention.** An [analysis of 6.9 million video sessions](https://dl.acm.org/doi/10.1145/2556325.2566239) recommends less than 6 minutes. These take about one minute each.

These studies support the design. They do not show that *this* tutor works. That needs a trial with your students, measured on a test without AI.

## Add a lesson

Ask your agent to use `issai-lesson-author`, or follow [its steps](skills/issai-lesson-author/SKILL.md) by hand. Videos are drawn by code and narrated by a local voice, so staff can fix a number and render again:

```
pip install -r video/requirements.txt          # ffmpeg is needed too
mkdir -p ~/models && cd ~/models
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd - && python video/render.py bayes-rule && python tools/make_previews.py bayes-rule
```

```
lessons/<id>/     student page, video.mp4, preview, captions
watch.html        video player, served by GitHub Pages
content/ topics/  short topics: source text, and the pages made from it
skills/           the four skills, tutor notes, generated lesson index
local/            the offline tutor, and a check of how well a model marks answers
video/            animation engine and one scene file per lesson
tools/ tests/     index builder and automatic checks
```

GitHub does not play video files in its file view. The **Watch** links open `watch.html` on GitHub Pages, which on a free account needs a public repository. Turn it on in Settings > Pages > Deploy from branch `main`.

If you move or rename the repository, run `python tools/build_index.py --base https://github.com/<owner>/<repo>`.

After you change the tutor skill, publish the package again: `cd skills && zip -r ../issai-socratic-tutor.zip issai-socratic-tutor && gh release upload skills-v1 ../issai-socratic-tutor.zip --clobber`

## Limits

- **Model answers are in the repository**, in `tutor-notes/`. Anyone with access can read them. They are for practice. Never add graded questions.
- Narration and captions are in English only. Russian and Kazakh search words need a check by a native speaker.
- The tutor can be wrong. So can the lessons, until someone who teaches the course has reviewed them: see `review` in the hidden block at the top of each page's source.

## Credits

The tutoring method is adapted from [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (MIT). Course content is condensed from the NU SCAI *BSc in Artificial Intelligence Program Specification*, effective Fall 2027. Narration uses [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), a synthetic voice. License: [MIT](LICENSE).
