# Final Tutorial Guide and Narration

Team DLLM • Software and Symbolic AI • Stage 3 • Learning edition 4.0 • 21 November 2026; restyle 25–26 November; 1080p re-render with subtitle tracks after teacher feedback, 27 November 2026

## Collection and viewing order

Watch in this order. Video 01 is the complete essential route through the module. Video 02 practises facts-and-rules reasoning in a short game story. Video 03 adds worked testing and planning examples. The numbers 01–03 are a viewing order, not chapter numbers. No programming is needed: a pen is enough, and Python 3 is optional for the code activities.

| Order and title | File | Duration | Size in decimal MB |
|---|---|---|---|
| 01 Software and Symbolic AI | DLLM_Video01_Software_and_Symbolic_AI.mp4 | 13:15 | 236.10 |
| 02 Facts Rules Inference | DLLM_Video02_Facts_Rules_Inference.mp4 | 05:20 | 90.02 |
| 03 Tests and Valid Plans | DLLM_Video03_Tests_and_Valid_Plans.mp4 | 03:22 | 60.37 |

All three videos share the same red-and-black comic visual style as the slides: slanted cards, cut-out title lettering, fact chips that turn red when derived, and a slow torn-page transition at the start of each chapter: the old page rips along a jagged edge and drifts apart to show the chapter title page, which then tears away the same way to reveal the content. Each MP4 is 1920×1080 at 60 frames per second (H.264, 128 kbps AAC audio) and under the 250 MB upload limit. Every video carries its full script twice: as captions drawn into the picture, and as a selectable English subtitle track (turn subtitles on or off in the media player); the same text is in DLLM_Video01/02/03_Captions.srt.

### Contents

<!--toc-->

<!--page-->

## Learning goals, prerequisites and practice links

| Video | Learning goal | Prerequisite | Practise with |
|---|---|---|---|
| 01 | Explain inputs and outputs; distinguish facts and rules; trace forward and backward reasoning; compare search and planning; inspect an expert-system recommendation and test changed facts. | Ordinary computer use. | Guide §§1.1–1.5 and §§2.1–2.7; slides 3–33. The predicate example, Prolog, the CPU cycle, translators and ELIZA (§2.8) are taught in the guide and slides, not in a video. |
| 02 | Distinguish given information from inferred conclusions and explain why missing support blocks a rule. | None: the opening introduces fact, rule and inference. Video 01 helps but is not essential. | Guide §§2.2–2.3 and §2.7; slides 20–25 and 31; TF11–TF14, MC11–MC13, OE04. |
| 03 | Choose boundary tests, interpret an expected/actual mismatch, explain regression testing, and check action preconditions and effects. | IF–THEN reasoning, introduced at the start. | Guide §1.5 and §2.5; slides 13–14 and 28; TF21–TF23, MC21–MC23, OE07–OE08. |

Rule labels in Video 02 (rule one, rule two) belong to the game example; the guide’s R1–R5 are the adviser rules. Permission inferred by a rule is different from the controller’s physical action of opening a door.

## Learning checks: where to pause

Some prompts are followed straight away by the answer, so pause as soon as the prompt starts.

| Video and time | What to do | Answer starts |
|---|---|---|
| 01 05:57 | Cases A–C: write the new conclusions and the first missing condition. | 06:45 |
| 01 10:48 (end of chapter) | Predict which test catches an adviser that keeps yesterday’s answer. | Immediately after the prompt |
| 01 11:49 | Explain what the adviser should do for Mina, using rule five. | Immediately after the prompt |
| 02 04:18 | On-screen prompt: badge valid and door powered, visitor list unknown. Can verified and entry allowed be established? | 04:26 |
| 03 00:43 | Which input exposes the lower-bound bug: 0, 1, 2 or 4? | 00:59 |
| 03 01:47 | Choose four boundary inputs for the range 2–6. | Immediately after the prompt |
| 03 02:19 | Can Plug run before Walk? | Immediately after the prompt |

After Video 02, apply Activity D (guide §2.3) to Mina’s case. After Video 03, try Activity E (§2.5) and OE08.

## Narration

The current files have no spoken narration: at the Content Lead’s request (26 November, confirmed on 27 November after the teacher’s feedback) the synthetic voice was removed and only the background music kept. The music is one steady original groove, the same throughout each video, with no sound effects at chapter changes, at about −20.6 LUFS. The full narration script is the caption text, shown on screen and printed in the chapter sections below. **Before submission:** the Video Tutorials brief expects intelligible narration, so the team should add one voice reading the captions, either a member’s own recording or a neural voice made with make_narration.py; both routes are in NARRATION_RECORDING_GUIDE.txt in DLLM_Stage3_Video_Support.zip. Caption timing note: in Video 03 the caption at 02:05 runs to 02:14.7 and the next one starts at 02:14.7 instead of 02:12.3, to give a speaker time for that long sentence; every other caption is unchanged.

## Supporting files and offline practice

Extract DLLM_Stage3_Video_Support.zip. examples/ contains both Python scripts, setup instructions and captured output; tests/ contains the adviser checks. No packages, accounts or network are needed. From the extracted folder run `python3 examples/study_space_adviser.py`, `python3 examples/boundary_demo.py` and `python3 -m unittest discover -s tests -v` (Windows: `py -3`). Without Python, use the printed examples and feedback in the guide. The complete narration below supports silent or offline review.

<!--page-->

## How the videos follow the video design standards

The standards below are those stated in the Final Video Tutorials brief; the separate rubric file was not available to the production team.

| Standard in the brief | How the final videos meet it | Where to see it |
|---|---|---|
| Do more than read the slides aloud: explain mechanisms and work through examples. | Every process is animated step by step: rules fire one at a time and their facts turn red, the BFS queue changes after each removal, the robot moves door by door, the number line shows expected and faulty results. | Video 01 03:44, 07:34; Video 02 01:46; Video 03 01:13 |
| Cut to the chase. | Each video reaches its first teaching content within 20 seconds; no branding sequence. | Video 01 00:19; Video 02 00:00; Video 03 00:14 |
| Show, not tell. | Diagrams, a game scene and comparisons carry each idea; text cards only label what is shown. | All three videos |
| Save the best for last. | Video 01 returns to Mina’s opening question and answers it with everything built; Video 03 ends with a missing-socket case. | Video 01 11:49; Video 03 03:03 |
| Learning checks with enough information and an explained answer. | Pause-and-predict points with the debrief after them. | See “Learning checks” above |
| Clear and readable after compression. | 1920×1080, 60 fps, high-quality encoding with no visible compression blocks; card text drawn large enough to read on a phone. | Before-and-after image below |
| Subtitles. | Burnt-in captions plus a selectable subtitle track in every file. | All three files |
| File size under 250 MB. | 236.10, 90.02 and 60.37 MB. | Table above |

## Improvement Summary

Sources used: the teacher’s written feedback on the videos (received 26 November 2026), the Final Video Tutorials brief, the earlier videos, and revision requests from the Content Lead (recorded in docs/ai-use.md). No learner-trial result has been invented.

| Feedback or problem | What changed and why | Location and verification |
|---|---|---|
| Teacher feedback: a video that reads the PPT aloud is ineffective; content should be presented dynamically and on demand. | The original videos were narrated slide pages (see the image below). The final collection replaces them with animated, step-by-step demonstrations timed to each sentence of the script, rebuilt on 25–26 November and kept in edition 4.0. | Videos 01–03; compare Video 03 at 01:20 below. |
| Teacher feedback: the file size was too small and the video was not clear enough. | Re-rendered on 27 November at 1920×1080 with a higher bitrate (from 1280×720). Files are now 236.10, 90.02 and 60.37 MB, against 15.30, 7.00 and 3.52 MB originally, all under 250 MB. | Checked with ffprobe; frames inspected at full size; full decode of each file. |
| Teacher feedback: there were no subtitles. | Every file now has burnt-in captions and a selectable English subtitle track, and the SRT files are in the support ZIP. | ffprobe lists a mov_text subtitle stream (language eng) in each file. |
| Teacher feedback: the audio was not clear. | The unclear synthetic voice was removed; audio is one steady original music track at a constant level (about 2 dB variation). By the Content Lead’s decision (27 November) no new narration was added, so the captions and subtitles carry the full explanation. | Not adopted in full: the brief expects intelligible narration. A member can add one with NARRATION_RECORDING_GUIDE.txt and make_narration.py. |
| Teacher feedback: did not follow the video design standards in the rubric or study its learning resources. | Added “How the videos follow the video design standards” above, mapping each standard in the brief to timestamps. The rubric file was not available, so its own resource list could not be checked. | This guide, section above. |
| Content Lead request: Video 02 needed a topic introduction, one consistent voice, no distracting labels and visible door crossings. | Added a spoken introduction to facts, rules and inference; one narration voice throughout (to be re-recorded for the restyled file); no character-name header or watermark; the character visibly passes through each doorway. An earlier horror-styled approach is not part of this collection. | DLLM_Video02_Facts_Rules_Inference.mp4 00:00–00:30 (introduction); door crossings about 02:10–02:21, 03:16–03:24 and 03:45–03:50. Checked in the restyled file against the caption file. |
| The final transfer case in Video 02 was not an explicit learning check. | Added an on-screen pause-and-predict prompt for the final transfer case (visual only, no extra narration). | Video 02 04:18–04:26. |
| Video 01 explained normal, missing, conflicting and changed inputs, but never showed a test that passes while a bug remains. | New Video 03 shows the passing middle test, the failing zero-seat case, the repair and regression testing. | DLLM_Video03_Tests_and_Valid_Plans.mp4 00:29, 00:59, 01:29. Answers match guide §1.5, MC21–22 and OE07. |
| Video 01 covers DFS and planning together in one chapter. | Video 03 develops planning separately: starting state, a blocked first action, state updates and a missing-socket case. | Video 03 02:05–03:03. Matches guide §2.5 and slides 19–20. |
| Video 01 was already effective. | Its script, chapter order and two-chapter section references were kept; only the visuals were rebuilt in the 25 November restyle. | DLLM_Video01_Software_and_Symbolic_AI.mp4. |
| Content Lead request 26 Nov: remove the narration, keep the music, keep the music the same throughout with no sudden bursts. | Narration removed; music rebuilt as one steady groove with a soft pad (the breakdown section and brass stabs were taken out) and all chapter sound effects (riser, impact, tile clicks, whoosh) removed. Music raised to a comfortable music-only level. Picture and captions unchanged. | All three MP4 files (video stream copied, not re-encoded). Checked: level varies by only about 2 dB across 2-second windows; about −20.6 LUFS, peaks −6 dBTP; full decode; durations unchanged. The brief’s narration requirement is now open (see Narration). |
| Content Lead feedback 26 Nov: the narration did not sound good. (Narration later removed; see the row above.) | Voice re-synthesised with slower, clearer pacing; processed with equalisation (warmth, less nasal tone and buzz, more presence), de-essing, compression and light ambience. Added make_narration.py so a neural voice such as Piper can replace it in one step on a computer with internet. Not adopted: changing the voice’s pitch settings, because they behaved inconsistently in tests. | All three MP4 files. Checked: speech present at every caption; loudness −15.4 to −15.7 LUFS; spectrum measured before and after; make_narration.py tested end to end on Video 03. |
| Content Lead request 26 Nov: add the narration. (Later removed.) | Narration synthesised sentence by sentence from the caption script with one open-source voice (Flite “slt”), pronunciation rules for codes such as R1, BFS, AI101 and open_A, then mixed over the music with automatic ducking. | All three MP4 files. Checked: every caption cue has speech within its first second and no speech falls outside a caption; loudness −15.4 to −15.9 LUFS; full decode; durations unchanged. Video 03 caption at 02:12.3 moved to 02:14.7 to match. |
| Content Lead request 26 Nov: add music in a similar style. | Original background music composed and synthesised for this project: 118 BPM acid-jazz funk in F minor (swung hi-hats, syncopated bass, electric-piano chords, string pads). The first version also had brass stabs and chapter sound effects; these were removed later the same day (see the first 26 Nov row). No music from the game or any other source is used. | All three MP4 files. Checked: no clipping; ducking command for a future voice tested with a stand-in voice (music drops about 11 dB under speech). |
| Content Lead feedback 26 Nov: too many quick jump cuts; transitions should be slower and gradual, like a comic page tearing, and less jittery. | Chapter changes are now a 1.25-second page tear (torn white paper edge, soft shadows, both halves drifting apart with eased motion), first from the old page to the title page and then from the title page to the content. Removed: the fast colour-slab wipe, bouncing title tiles, the split cover, overshoot and ghost trails on cards, flashes and screen shake on rule changes, and the fast robot bobbing. Cards now glide and fade in and out over about half a second; state changes crossfade with a slight swell; captions keep a steady box while the words fade; the background drifts more slowly. | All three MP4 files. Checked: frames inspected through each kind of transition; full decode at 60 fps; durations unchanged. Each chapter’s content is fully visible about 3 seconds after the chapter starts (about 1.5 seconds before); captions and their times are unchanged. |
| Content Lead request 26 Nov: smoother animation. (Transitions later slowed; see the row above.) | Re-rendered at 60 fps with continuous motion: chapter transitions where panels sweep in, title tiles drop in one by one and the cover splits open; cards cascade in with overshoot and slide out when replaced; rule stamps slam in with a short shake; chips flash on change; bursts spin in and sway; the current search node pulses; Jonathan bobs and leaves motion lines. Same scripts and times. | All three MP4 files. Checked: full decode at 60 fps; durations unchanged; frames inspected at transitions, pauses and door crossings. On-screen items now appear about one second after each chapter starts, after the title card. |
| Content Lead request 25 Nov: make the videos more engaging, in the same style as the restyled slides. | All three videos rebuilt as animated visuals timed to every caption: rules stamp FIRES or BLOCKED, fact chips appear and turn red when derived, Jonathan’s doors slide open, BFS lights up node by node, number lines show the boundary bug. Same scripts and chapter times. | All three MP4 files, every chapter. Checked: full decode, durations 13:15, 5:20, 3:22 unchanged; frames inspected at chapter openings, pauses and door crossings. |
| Self-check 25 Nov (AI-assisted): several prompts give the answer immediately, so a viewer who does not pause sees it first. | This guide now lists every learning check with the time its answer starts, and tells viewers to pause as soon as a prompt begins. Re-editing the videos to add pause gaps is left as a next improvement. | “Learning checks: where to pause” above. Times checked against the caption files. |

![Final Video 03 at 01:20: the zero-seat expected/actual mismatch appears alongside passing boundary cases.](../assets/video03-example.png)

**Not yet evidenced:** another member’s full viewing of all three final files and a non-author learner trial. The team verification form records names, dates, timestamps, actual answers, confusion and corrections. Technical checks and AI review do not replace these people.

<!--page-->

![Before: the original Video 03 at 01:20 was a narrated text page at 1280×720 in a 3.52 MB file. After: the final Video 03 at 01:20 animates the boundary table and number line at 1920×1080 with subtitles.](../assets/evidence/video-before-after.png)

## Video 01 actual chapter timestamps and full narration

### 00:00 Software & Symbolic AI

Welcome to Team DLLM's tutorial on software and symbolic artificial intelligence. We will follow one everyday problem: helping Mina find a place to study. Along the way, you will predict what the system should do and explain the evidence behind its answer.

### 00:19 Can AI make the right recommendation?

Mina needs a quiet place to study, but we do not know whether the room is open. Should the system recommend it? A confident answer might sound helpful, but imagine Mina walking across campus only to find a locked door. Before answering, the system needs to distinguish what it knows from what it is merely assuming. Keep your prediction in mind. We will return to this question after building and testing a small reasoning system.

### 00:48 What will we discover?

Our route begins with software: how information enters a program and becomes an output. We then represent knowledge as facts and rules, and trace how a conclusion follows. After a short activity, we will compare search with planning and bring the pieces together in an expert system. Finally, we will test what happens when information is missing, conflicting, or out of date. You only need a pen and ordinary IF-THEN reasoning. No programming experience is required.

### 01:22 From input to output

Think of the adviser as an application running on a computer. Hardware is the physical equipment, while system software provides services that applications use. The inputs include Mina's needs and information about rooms. Processing applies the instructions, and the output might be a recommended space with reasons. But a question can also be a useful output. If availability is unknown, the system should ask whether the room is open. An algorithm describes precise steps for the task. A program implements those steps in a language a computer can execute. Our first design decision is therefore about behaviour: what should happen when essential information is missing?

### 02:09 How does AI represent knowledge?

Symbolic AI represents knowledge explicitly so that a system can operate on it. In this small example, quiet means that the learner needs quiet. Solo means the learner studies alone. Open means that the quiet room is open. A fact is information accepted for this case. A rule states what may follow when its conditions hold. Rule one says that quiet and solo support suitable. Rule two says that suitable and open support recommend. Notice the modelling assumption: we already treat this room type as quiet. Suitable is only an intermediate match in this simplified model. It is not yet a recommendation, and it does not prove that a real room is open. Later we will check actual room properties.

### 03:01 How does the system think?

The logical operators tell us how conditions combine. AND needs both conditions: quiet alone does not satisfy quiet AND solo. OR is inclusive here, meaning at least one condition is true, including the case where both are true. NOT reverses a known Boolean truth value: true becomes false, and false becomes true. But be careful with missing information. If we have no information about open, we cannot automatically say NOT open. Unknown availability and confirmed closure are different situations. In the next example, watch how checking every AND condition controls whether a rule can fire.

### 03:44 Start with facts, find a conclusion

Start with three facts: quiet, solo, and open. Check rule one. Both quiet and solo are present, so the system derives suitable. That conclusion is added to the facts available for reasoning. Now check rule two. Suitable has just been established, and open was given at the start. Both conditions are supported, so the system derives recommend. This is forward chaining: begin with known facts, apply matching rules, and use new conclusions to support later rules. The recommendation was not supplied as an input. The system inferred it. A useful explanation can show the complete chain: quiet and solo supported suitable, then suitable and open supported recommend.

### 04:34 One missing fact changes everything

Now remove open from the starting facts. We still have quiet and solo, so rule one produces suitable. What happens at rule two? Its first condition is available, but its second condition is not. The system cannot establish recommend using this rule. This does not mean that the room is definitely closed. It means we lack evidence that it is open. The practical next step is to ask about availability. If a later observation supplies open, rule two can then fire. This is why identifying missing support matters as much as finding a successful chain.

### 05:17 Start with a goal, find its evidence

We can also start with a question: can we establish recommend? Rule two tells us that we need suitable and open. To support suitable, rule one requires quiet and solo. We therefore work backwards from the desired conclusion to the facts that would support it. This approach is called backward chaining. It does not mean reversing an implication. We are checking the premises of rules that could establish a goal, not assuming those premises are true because we want the goal to succeed. If open is missing, the goal remains unsupported until we obtain the necessary information.

### 05:57 Can you think like AI?

Now you become the inference engine. Use the same rules: quiet AND solo gives suitable, and suitable AND open gives recommend. Case A contains quiet, solo, and open. Case B contains quiet and solo. Case C contains solo and open. For each case, write down the new conclusions and identify any missing condition. Do not add facts simply because they would make the answer work. Pause the video now and try all three cases before continuing.

### 06:45 Let’s check your answer

In case A, rule one derives suitable, then rule two derives recommend. In case B, rule one still derives suitable, but open is missing, so rule two cannot establish a recommendation. In case C, quiet is missing, so rule one cannot produce suitable. Having open does not repair that missing condition. Here is a quick transfer question. Suppose ticket AND gate open implies may enter. Does knowing may enter alone prove ticket? No. The rule gives one direction of support. It does not say that this is the only way someone could be allowed to enter. When you explain a conclusion, identify the rule and the facts supporting it rather than reading the arrow backwards.

### 07:34 How does AI explore different paths?

Sometimes a system must explore alternative states rather than match a single rule. Our directed graph has edges from S to A and B, from A to G, from B to C, and from C to G. S is the start and G is the goal. Breadth-first search explores by depth. For this trace, choose A before B, mark states when they enter the queue, and check for the goal when removing a state. Remove S and queue A, B. Remove A and add G, giving B, G. Remove B and add C, giving G, C. Remove G and stop. The removal order is S, A, B, G. But the returned path is S, A, G. B was explored without becoming part of that solution. When every action has the same cost, breadth-first search finds a path with the fewest actions.

### 08:24 Different search strategies, different paths

Depth-first search can choose a different route. If it explores the B branch first, it can follow S, B, C, G. That route uses three actions, while the breadth-first route uses two in this graph. Depth-first search does not generally guarantee the fewest actions. Planning adds another question: are the actions valid in the current state? Walking requires being at the entrance and having a free desk. It adds at desk and removes at entrance. Plugging in requires being at the desk and having a working socket. Predict what fails if we plug in before walking. The at-desk condition has not been established. Even after walking, we still need evidence that the socket works. Knowing the goal is not enough; each action needs its preconditions.

### 09:17 Inside an expert system

An expert system organizes this reasoning into components. The knowledge base stores general rules. Working memory holds facts about the current case, such as Mina's needs and today's room information. The inference engine checks which rules apply and records the conclusions. The interface collects information and presents the result to the user. These parts cooperate: the interface supplies case information, the engine consults the rules, and the system explains which facts supported its answer. That explanation makes the reasoning easier to inspect. It does not guarantee that the original observations were accurate.

### 10:00 Let’s make the system smarter

Our first model assumed that the room type was quiet. Now we make the distinction between needs and room properties explicit. Quiet and power describe what Mina wants. Open A, quiet A, and power A describe the room. Rule four combines Mina's two needs into needs quiet power. Rule five requires that combined need plus all three properties of Room A before deriving recommend A. Wanting power does not establish that the room has a socket. This stronger rule checks both sides of the match. Trace it: derive the combined need, check that Room A is open, quiet, and has power, then recommend it as a candidate. If any required property is unsupported, the rule cannot establish that conclusion.

### 10:48 Can we trust the result?

A successful normal case is only the beginning of testing. Write the expected result before running each case. If every required fact is present, derive recommend A. If open A is missing, do not derive the recommendation and ask about availability. If both open A and closed A are supplied, validation should reject the conflicting status. That rejection is an application check in addition to the positive inference rules. Finally, suppose Room A was open yesterday but is closed today. The old recommendation must not remain. Our simple approach recomputes from current facts and removes conclusions that no longer have support. Positive forward chaining alone does not automatically retract old conclusions. Pause and predict which of these tests would catch an adviser that keeps displaying yesterday's answer. The changed-status test catches that stale-result fault.

### 11:49 Can AI make the right recommendation?

Return to Mina. She needs quiet and power. We know Room A is quiet and has power, but availability is unknown. What should the adviser do, and why? Pause and explain your answer using rule five. The system should ask whether Room A is open. It cannot establish recommend A because one required condition is missing. Once reliable current information confirms that condition, the rule may support a recommendation. Facts supply information, rules support inference, and testing checks behaviour across cases. A trace explains how an answer follows within the model. Its real-world reliability still depends on accurate inputs and suitable rules.

### 12:38 Sources and learning

The references on this slide support further study of software, logic, search, planning, and expert systems. For practice in our revised study guide, use section one point five for testing, two point three for chaining, two point four for search, two point five for planning, and two point six for expert systems. Try the related activities before checking their feedback.

### 13:02 Thank you

Thank you for learning with Team DLLM. Before trusting a recommendation, ask what is known, which rule applies, and what evidence is still missing.

<!--page-->

## Video 02 actual narration and sequence

The following timestamps follow the refined recording and retained room-transition export. Rule labels inside the game belong to that game example; the guide uses its own labelled adviser rules.

### 00:00 Topic introduction

How can a computer reason using facts and rules? That is our topic today. We will explore symbolic AI: representing information with clear labels, and using explicit rules to work out conclusions. A fact is information the system has. A rule describes what follows when its conditions are met. Applying a rule to reach a conclusion is called inference. Follow Jonathan through three locked doors. Watch which facts support each decision, and what happens when information is missing.

### 00:30 Game sequence 1

Meet Jonathan, a robot carrying a new battery. Its job is to reach the control room. Three doors block the way. To pass each door, Jonathan needs an answer supported by facts and rules.

### 00:43 Game sequence 2

First, the badge scanner checks Jonathan. The result says: badge valid. Next, the visitor list is checked. Jonathan is on the list. These two results are facts: information available to the system.

### 00:58 Game sequence 3

Here is rule one. If the badge is valid AND Jonathan is on the list, then Jonathan is verified. Verified simply means that Jonathan has passed this identity check. A rule tells the system what conclusion it can make when the conditions are met.

### 01:14 Game sequence 4

Look at the first condition: badge valid. We have it. Look at the second: on the list. We have that too. Both conditions are supported, so the rule works. If either piece of information were missing, this rule would not be enough to verify Jonathan.

### 01:31 Game sequence 5

The system now adds a new card: verified. We did not give it that card at the start. It worked out the conclusion using the two facts and rule one. This step is called inference. The original facts stay available. They are not used up.

### 01:46 Game sequence 6

The door also reports that its power is on. Rule two says: verified AND door powered means entry allowed. Verified came from rule one. Door powered came from a reading. Together, they support entry allowed. This is forward chaining: start with facts, apply a rule, and use the result to help another rule.

### 02:07 Game sequence 7

The system has worked out that entry is allowed. The game controller now sends an open command. The door slides apart, and Jonathan rolls through. Permission is the conclusion. Opening the door is the action taken afterwards.

### 02:21 Game sequence 8

Jonathan reaches the laboratory. The rule here says: verified AND lab clearance means lab entry allowed. We know Jonathan is verified. But the clearance report is missing. So this rule cannot yet give Jonathan permission to enter.

### 02:36 Game sequence 9

Does a missing clearance report mean Jonathan has been refused? No. It means we do not know yet. Confirmed yes, confirmed no, and unknown are different situations. Here, the system has unknown information. The door stays locked while Jonathan checks the terminal.

### 02:54 Game sequence 10

Jonathan rolls over to the terminal. The terminal looks up the current clearance record. It returns a result: lab clearance confirmed. Now we have the missing fact. The system obtained evidence instead of guessing.

### 03:08 Game sequence 11

Check the same rule again. Jonathan is verified, and lab clearance is confirmed. Both conditions are now supported. The system concludes: lab entry allowed. The door opens. The rule did not change. The available information did.

### 03:24 Game sequence 12

One door remains. Its rule says: lab entry allowed AND cooling ready means core entry allowed. The first condition is already supported by our earlier conclusion. The cooling status is still unknown. Jonathan checks the cooling console. The sensor reports: cooling ready. Now the rule supports core entry allowed.

### 03:45 Game sequence 13

The final door opens. Jonathan enters the control room and places the battery in its socket. The equipment powers up. Every permission in this game followed from a rule with all its conditions supported. That is how the system worked out what Jonathan was allowed to do.

### 04:01 Game sequence 14

Here is the whole idea in three steps. First, collect facts: the information we have. Second, check the rule: are all its required conditions supported? Third, add the conclusion. That conclusion can help another rule, creating a chain.

### 04:18 Game sequence 15

Now imagine another robot. Its badge is valid, and the door has power. But its name has not been checked against the visitor list. Rule one cannot establish verified because the list result is missing. Without verified, rule two cannot establish entry allowed. The useful next step is to check the list, not to guess the answer.

### 04:39 Game sequence 16

We represented information using clear labels, such as badge valid and verified. We supplied rules explaining how those labels connect. The system followed the rules to work out conclusions. That is the symbolic reasoning shown here. It did not learn these rules by playing the game. And a clear explanation does not guarantee a correct answer if the facts or rules are wrong.

### 05:02 Game sequence 17

Remember Jonathan: facts give us information, and rules help us work out what follows. Check every required condition. When information is missing, find it instead of pretending to know. A useful question for any rule-based decision is: what facts and what rule support this answer?

<!--page-->

## Video 03 actual chapter timestamps and full narration

### 00:00 Tests and valid plans

Why can a program pass a test and still be wrong? In this lesson, we will expose one small software bug, then check a plan one action at a time. You only need to understand if and then. Pause whenever you want to try a prediction.

### 00:14 Define the requirement first

Our booking form accepts a whole number of seats from one to four, including both endpoints. Two seats should be accepted. Zero seats should be rejected. We are testing integers here. Checking text or missing input would be a separate task.

### 00:29 A passing test can miss the fault

The faulty code accepts zero to four. Watch the test at two seats. The expected result is accept. The faulty code also says accept, so the test passes. But this input cannot distinguish the required rule from the faulty rule.

### 00:43 Pause and predict

Which input would expose the lower-bound bug: zero, one, two, or four? Write the expected result and the result you think the faulty code will produce. Pause now before the answer appears.

### 00:59 Zero reveals the bug

Zero is the useful choice. The requirement rejects it, but the faulty condition accepts it. That difference is a failing test. The boundary is where the allowed behaviour changes. Test just outside it as well as at the endpoint.

### 01:13 Check both boundaries

Now try zero, one, four, and five. We expect reject, accept, accept, and reject. The faulty code is wrong only for zero among these four inputs. Change the lower comparison from zero to one, then run all four tests again.

### 01:29 Testing and debugging have different jobs

Testing compared expected and actual results. Debugging located and repaired the wrong comparison. Repeating the saved tests after the change is regression testing. These passes increase confidence for the tested cases. They do not prove that every possible input is handled correctly.

### 01:47 Transfer the idea

Suppose the requirement changes to two through six inclusive. Pause and choose four boundary inputs. The answer is one, two, six, and seven. One and seven must be rejected; two and six must be accepted. You can check this reasoning in guide section one point five and question M C twenty-two.

### 02:05 Planning also checks conditions

Now our goal is to plug in a laptop. The starting state says we are at the entrance, the desk is free, and the socket works. Walk requires being at the entrance and a free desk. Plug requires being at the desk and a working socket.

### 02:19 Can Plug run first?

Pause and predict whether Plug can run before Walk. It cannot. We are not yet at the desk. Knowing the goal does not supply that missing condition. A valid plan checks every action against the current state.

### 02:35 Walk updates the state

Perform Walk. Add at desk, and remove at entrance. The desk-free and socket-working facts stay because this action does not change them. Now both Plug conditions are known, so Plug can run and add laptop plugged. The order matters.

### 02:50 Remove one piece of information

Start again, but this time the socket status is unknown. Walk can still run. Plug cannot, because socket working is missing. The next step is to check the socket. Missing evidence does not prove the socket is broken.

### 03:03 Explain the reason for each result

Try the planning activity in section two point five, then question O E eight. Explain the first unsupported action, not just whether the plan works. For tests, write inputs and expected outputs. For plans, write preconditions and state changes. Both habits make a conclusion easier to check.

## Sources and production

The guide gives full source introductions for Harvard CS50x, UC Berkeley CS188, Poole and Mackworth, and the CLIPS User’s Guide. The facts/rules, search and planning examples are fictional DLLM teaching adaptations. AI assistance was used for drafting and visual coding. The 25 November visuals are original: the style is inspired by the red-and-black look of the game Persona 5, but no logos, characters, fonts, interface screens, catchphrases or music from the game are used. The background music and sound effects are original, synthesised in code for this project; they imitate no specific piece. The narration is synthetic (Flite, CMU “slt” voice, open source); no person’s voice was cloned. The earlier versions used synthetic Piper narration.
