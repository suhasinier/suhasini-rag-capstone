# Golden Set Notes

## 1. Coverage Mix

The Golden Set contains 20 manually constructed questions for the CBSE Class 9 Curriculum Assistant, intended for teachers and students. The questions cover three evaluation categories:

- **Happy-path: 14 entries (g001–g014)** — straightforward questions covering curriculum, learning outcomes, assessment, competency-based education, experiential learning, pedagogy, inclusive education, foundational learning, education frameworks, teacher and student roles, curriculum planning, and education policy.
- **Harder: 4 entries (g015–g018)** — questions requiring reasoning across multiple concepts, combining conditions, or interpreting relationships between learning outcomes, assessment, learner support, experiential learning and pedagogy.
- **Edge: 2 entries (g019–g020)** — questions outside the selected CBSE/NCERT education-document corpus or the intended scope of the assistant. These test whether the system can recognize insufficient evidence and avoid inventing answers.

The 14/4/2 distribution provides a mixture of routine questions, reasoning-intensive questions and out-of-scope cases.

The set primarily evaluates general curriculum, pedagogy and assessment understanding. It does not yet provide extensive coverage of individual Class 9 subject-specific topics.

## 2. Sourcing

The Golden Set questions were manually constructed for this CBSE Class 9 Curriculum Assistant project. They were based on the intended use case and broad education topics relevant to the selected CBSE/NCERT curriculum and education documents.

The questions represent plausible queries from teachers and students about curriculum, learning outcomes, assessment, pedagogy, inclusion and education frameworks.

The entries were not collected from an actual production support-ticket or user-query dataset. Therefore, they should be treated as a manually constructed evaluation baseline rather than a statistically representative sample of real user traffic.

The ideal answers describe the expected information and reasoning rather than requiring one exact wording. The harder and edge entries were deliberately included to test integrated reasoning and the ability to handle questions outside the selected document scope.

The source descriptions in the JSONL entries identify the intended document areas. They should not be interpreted as proof that every individual answer has already been checked against a specific document section.

## 3. Hardest to Write

The **edge cases** were the hardest to design because the expected behaviour is not simply to provide an answer. The assistant must recognize when a question is unsupported by the selected CBSE/NCERT education corpus or falls outside its intended scope.

The harder questions were also important because they test a limitation of simple retrieval: a system may find information about individual concepts but still produce an incomplete or incorrect answer when a question requires combining multiple concepts or interpreting a condition.

These cases provide useful tests beyond straightforward document lookup and help evaluate whether the assistant can respond responsibly when the available evidence is insufficient.