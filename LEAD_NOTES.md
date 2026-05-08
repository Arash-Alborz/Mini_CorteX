# LEAD_NOTES.md

EXPLANATION ON HOW I DID THE PROJECT: I spent almost all of the 4 hours but mostly for the CV. Since I was interested I have been looking around your website and had an idea on how to build the conversational AI part. But on the CV, I tried a rule-based code that GPT gave me, and since I didn't undertand it, I decided to do vision LLM approach. I have also spent some extra time on trying out different prompt types. Especially the confidence part was tricky, so I had to do some try and error which took some extra time.

I used the normal ChatGPT to get some help with the codes, and wlaos for organizing the writings of README.md, since it makes it easier and also to debug the codes. 

## Section A – Team Task Breakdown

As Tech Lead, I would split the work across three people as following:

- **Intern 1 (Core Inspection – Task 1):**
  Responsible for implementing the `inspect_image` function. However, depending on what approach the team takes, detailed tasks would be different, e.g. if using pretrained models, then intern should run different models, evaluate and find best ways to improve them. And if it is rule-based, then the intern must work mostly on enhancing the code. But in case of the approach I have taken here, the tasks mostly include evaluating and benchmarking Vision LLMs, integrating APIs, enhancing JSON schema enforcement, and of course, prompt design. Yet in all the approaches, data gathering, cleaning and handling as well as error handling are critical.

- **Intern 2 (Insight Layer – Task 2):**
  Responsible for the LLM-based explanation part. Such as prompt design, generating clear non-technical insights (based on the users), and handling fallback behavior. Also evaluating LLMs, especially fine-tuning LLMs for the downstream task.

- **My Role (Tech Lead):**
  I would define the overall architecture, ensure clean interfaces between modules, review both implementations, and integrate them into a working pipeline. I would also set standards for code structure, testing, and documentation. I would further compare models, ensure if both parts are aligned with each other or not. For example, if intern 1 is working on a specific model or approach, but the model intern 2 is using cannot handle the output of the first model, then it might turn out to be wasted time. So coordination is crucial.

**Why this split:**
Task 1 and Task 2 are somehow independent (vision perception vs. nlp reasoning), so parallelizing them increases speed and reduces dependency bottlenecks. If intern 1 is good in general AI or especially in vision models, then they can work better in their area, also if he/she is not comfortable with NLP, then the coordinator can explain basics, so that they understand what happens. Same is also true for intern 2. This is how a team of experts from different domains can work together the best way in my opinion.

**Daily Standup:**
- Each person gives a short update: progress, report, what comes next.
- Focus on solving problems quickly (API issues, data format mismatches, etc.)
- Based on problems or tasks ahead, assign tasks to each intern.
- Keep it short and action-oriente.

---

## Section B – Risk Log

1. **Unreliable or inconsistent LLM outputs**
   - Risk: The Vision LLM may return incorrect or poorly formatted results (e.g., invalid JSON or hallucinated defects).
   - Mitigation: Enforce strict JSON schema via prompt design and add robust parsing with fallback logic.

2. **Language**
   - Risk: LLM language might be too technical or too vague.
   - Mitigation: fine-tuning, stricter prompt engineering, such as extra set of prompts for different purposes.

3. **Overconfidence in predictions**
   - Risk: The model may assign high confidence to uncertain detections, leading to incorrect decisions.
   - Mitigation: Constrain confidence through prompt engineering and validate with labeled data in production.

---

## Section C – What I Would Improve

With two extra days, I would replace the Vision LLM-based inspection with a lightweight, domain-specific model (e.g., a pre-trained or fine-tuned YOLO model). Since I have very limited knowledge and experience with CV, I went for the LLM approach to be on the safe side in such a short time, but after learning more about these models, I would definitely use pretrained models. Also in the LLm for the conversation part, although not possible in 2 extra days to fine-tune models with noe data, but I would have at least worked on sets of prompts instead of only one prompt. And tried different prompt strategies.

**Why:**
- More reliable and consistent detection
- Better suited for real-time industrial environments (precision-oriented)

Additionally, I would:
- Add structured logging (CSV or database) for inspection history. This is very important, since without it, how can the system predict real failure in the system. An extra code would be statistical analysis of the production line, such as defect rate on different machines, The rates will go into LLM, where it can also give a summary on the statistics. 
