# The problem-book corpus: 100 famous question sets, compared

version: 1.0.0 (2026-11-30)
status: reference
companion to: standard.md v1.2.0, patterns.md, review-checklist.md

## Purpose

This table benchmarks the question standard against the hundred
problem sets with the strongest reputations across mathematics,
physics, and statistics. Each row records how the book handles the
dimensions our standard governs: difficulty marking, hint
architecture, answer style, trap culture, and ladder structure. The
final column names what this repo adopts. Where the corpus disagrees
with a rule we shipped, the disagreement is logged and the rule is
re-examined in the synthesis at the end.

Conventions in the column values:

- **Difficulty**: how the book marks or implies problem hardness.
- **Hints**: whether and how the book stages assistance before the
  full solution.
- **Answers**: what the reader gets after attempting (numeric key,
  argument, full solution, remark).
- **Traps**: whether wrong-answer paths are deliberately baited and
  diagnosed.
- **Ladders**: whether problems form progressive families or stand
  alone.
- **Adopted**: the spec element this row feeds (rule numbers cite
  standard.md v1.2.0; P1-P4 are the new patterns in patterns.md).

## Mathematics

| # | Book | Year | Difficulty | Hints | Answers | Traps | Ladders | Adopted |
|---|------|------|------------|-------|---------|-------|---------|---------|
| 1 | Polya & Szego, Problems and Theorems in Analysis I | 1925 | unmarked, ordering implies | separate hint section, then solutions | full solutions, terse | no | graded within themes | two-stage disclosure (rule 9, P1) |
| 2 | Polya & Szego, Problems and Theorems in Analysis II | 1926 | same as I | same | same | no | same | same |
| 3 | Polya, How to Solve It | 1945 | none | the four-step method IS the hint | method commentary, worked | no | heuristic stages | rule 7's key-idea-first answers |
| 4 | Polya, Mathematical Discovery | 1962 | none | pattern tables | worked, with commentary | some | pattern families | M2 family template (P4) |
| 5 | Demidovich, Problems in Mathematical Analysis | 1950s | unmarked | none | numeric answers, odd-numbered only | no | huge recognition banks | rule 1's bank-and-recognition slot (M3) |
| 6 | Kaczor & Nowak, Problems in Math Analysis I | 2000 | unmarked | solutions only, split section | full proofs | no | tight technique ladders | rule 6 ladders, slot 6 payoff |
| 7 | Kaczor & Nowak, II | 2001 | same | same | same | no | same | same |
| 8 | Kaczor & Nowak, III | 2003 | same | same | same | no | same | same |
| 9 | Arnold, Problems for Children 5 to 15 | 2004 | none | none | one-line paradox resolutions | the naive answer IS the trap | none; single aphorisms | pattern 10, paradox slot 5 |
| 10 | Gelfand, Glagoleva & Shnol, Functions and Graphs | 1969 | none | prompts inside prose | worked constructions | some | strict construction sequence | rule 6, slot 1 |
| 11 | Gelfand & Shen, Algebra | 1993 | none | prose prompts | worked | no | construction sequence | same |
| 12 | Gelfand, Trigonometry | 2003 | none | prose prompts | worked | no | construction sequence | same |
| 13 | Engel, Problem-Solving Strategies | 1998 | chapter = technique | none | full solutions | no | chapter-level technique ladders | rule 6, P4 families |
| 14 | Shklarsky, Chentzov & Yaglom, USSR Olympiad Problem Book | 1962 | groups by technique | none | full solutions with remarks | yes, classic misreads | grouped sets | M1 remark convention |
| 15 | Yaglom & Yaglom, Challenging Math Problems I | 1954 | graded by hint depth | three-level hint system | full solutions + appendix | some | thematic groups | P1 three-stage hints |
| 16 | Yaglom & Yaglom, Challenging Math Problems II | 1967 | same | same | same | some | same | same |
| 17 | Zeitz, The Art and Craft of Problem Solving | 1999 | none | strategies chapter before problems | worked | some | strategy-grouped | rule 7 key-idea-first |
| 18 | Andreescu & Feng, 103 Trigonometry Problems | 2004 | olympiad round implied | none | full solutions | no | single-technique book | P4 families |
| 19 | Andreescu & Feng, 102 Combinatorial Problems | 2003 | escalating order | none | solutions section | no | escalating | rule 6 slope |
| 20 | Andreescu & Gelca, Putnam and Beyond | 2005 | section by field | none | full solutions | some | field-grouped | M3 exam-bank |
| 21 | Andreescu & Andrica, Number Theory | 2009 | unmarked | none | full solutions | some | theory-ordered | slot 6 |
| 22 | Savchev & Andreescu, Mathematical Miniatures | 2003 | none | none | essay solutions naming the idea | the idea IS the bait | none; miniatures | rule 7's opening sentence |
| 23 | Newman, A Problem Seminar | 1982 | rough order | none | full solutions, honest | no | loose themes | rule 5 self-containment |
| 24 | Steele, The Cauchy-Schwarz Master Class | 2004 | none | none | worked in-text | some | one inequality, many costumes | P4 families |
| 25 | Halmos, Linear Algebra Problem Book | 1995 | none | Socratic questions ARE the hints | full answers with commentary | yes | Socratic sequence | P1 nudges |
| 26 | Halmos, Problems for Mathematicians Young and Old | 1991 | none | none | full, opinionated | some | none | rule 7 argument style |
| 27 | de Souza & Silva, Berkeley Problems in Mathematics | 1998 | exam year | none | full solutions | no | exam-bank integration | M3, problem-set slot |
| 28 | Lovasz, Combinatorial Problems and Exercises | 1979 | unmarked | hints and solutions in separate sections | proofs | no | hard families | rule 9 stages |
| 29 | Prasolov, Problems and Theorems in Linear Algebra | 1991 | unmarked | none | proofs | no | theorem-decomposition | slot 6 |
| 30 | Prasolov, Problems in Plane Geometry | 2006 | unmarked | none | proofs | some | theme groups | rule 6 |
| 31 | Sharygin, Problems in Plane Geometry | 1986 | unmarked | none | solutions or answers | some | visual families | P4 |
| 32 | Knopp, Problem Book in the Theory of Functions | 1952 | unmarked | none | solutions section | no | technique banks | M3 |
| 33 | Tao, Solving Mathematical Problems: A Personal Perspective | 2006 | none | strategy commentary before each | full worked solutions with decisions shown | no | escalation | rule 7 + M1 remarks |
| 34 | Graham, Knuth & Patashnik, Concrete Mathematics | 1994 | numeric heat rating + time estimate per exercise | answers to ALL exercises in back | full answer writeups | some | technique spirals | M2 difficulty rubric, M2 time rating |
| 35 | Knuth, The Art of Computer Programming | 1968 | numeric difficulty 00-50 | none | answers volume | no | graded exercise runs | M2 rubric's numeric extreme |
| 36 | Arnold, The Trivium (100 problems) | 1991 | none | none | none (unproved list) | no | area-tagged | rule 5 self-containment |
| 37 | Kedlaya, Poonen & Vakil, The Putnam Competition 1985-2000 | 2002 | A-1/B-6 position implies | none | full solutions + commentary + grades | some | exam pairs | M3, rule 7 |
| 38 | Rademacher & Toeplitz, The Enjoyment of Mathematics | 1957 | none | none | full proofs in-text | no | one theorem per essay | M1 remark |
| 39 | Yaglom, Geometric Transformations I-IV | 1962-79 | volume implies | partial | solutions collected | some | transformation ladders | rule 6 |
| 40 | Andreescu & Gelca, Mathematical Olympiad Challenges | 2000 | section = technique | none | full solutions | some | technique ladders | P4 |

## Physics

| # | Book | Year | Difficulty | Hints | Answers | Traps | Ladders | Adopted |
|---|------|------|------------|-------|---------|-------|---------|---------|
| 41 | Irodov, Problems in General Physics | 1988 | numeric marks | none | numeric answer key, no routes | no | chapter banks, mixed | rule 2 economy, rule 8 key |
| 42 | Irodov, Atomic and Nuclear Physics problem book | 1980 | same | none | same | no | same | same |
| 43 | Krotov, Aptitude Test Problems in Physics | 1987 | unmarked | none | full solutions, estimate-first | yes, method traps | none; standalone insights | pattern 5, rule 8 estimate hook |
| 44 | Gnadig, Honyek & Riley, 200 Puzzling Physics Problems | 2001 | star glyphs | faint hint glyphs | full solutions + generalising remarks | yes | none; puzzles | M1 remarks, rule 8 |
| 45 | Gnadig, Honyek, Riley & Vig, 200 More Puzzling | 2018 | same | same | same | yes | none | same |
| 46 | Morin, Introduction to Classical Mechanics | 2008 | stars per problem | none | solutions in appendix | some | phenomenon ladders (a)-(f) | rule 6, problem-set slot |
| 47 | Savchenko, Problems in Physics | 1988 | unmarked | none | numeric answers | no | massive graded banks | M3 |
| 48 | Sena, Questions and Problems in Physics | 1972 | unmarked | none | numeric answers | no | banks | M3 |
| 49 | Saraeva, Problems in Physics | 1988 | unmarked | none | numeric answers | no | banks | M3 |
| 50 | Zubov & Shalnov, Problem Book in Physics | 1968 | unmarked | none | numeric + some worked | no | banks | M3 |
| 51 | Kalda, Olympiad physics booklet series | 2000s | stars | theory primer per booklet | full solutions in booklet | some | strict problem families teaching one tool | P4 family template, rule 6 |
| 52 | Rees, Physics by Example: 200 Problems and Solutions | 1994 | escalating | none | full solutions | some | loose escalation | rule 8 |
| 53 | Lim (ed.), Problems and Solutions on Quantum Mechanics | 1998 | exam source | none | full solutions | no | exam bank | M3 |
| 54 | Lim (ed.), Problems and Solutions on Mechanics | 2001 | exam source | none | full solutions | no | exam bank | M3 |
| 55 | Lim (ed.), ...Atomic, Nuclear and Particle Physics | 1998 | exam source | none | full solutions | no | exam bank | M3 |
| 56 | Lim (ed.), ...Electromagnetism | 1998 | exam source | none | full solutions | no | exam bank | M3 |
| 57 | Lim (ed.), ...Thermodynamics and Statistical Physics | 1990 | exam source | none | full solutions | no | exam bank | M3 |
| 58 | Lim (ed.), ...Optics | 1998 | exam source | none | full solutions | no | exam bank | M3 |
| 59 | Squires, Problems in Quantum Mechanics | 1995 | unmarked | hints section | solutions section | no | chapter banks | rule 9 |
| 60 | Ter Haar, Problems in Quantum Mechanics | 1975 | unmarked | hints | solutions | no | banks | rule 9 |
| 61 | Japan Physics Olympiad Committee, Basic to Advanced Exercises | 2013 | explicit Basic/Advanced tiers | none | full solutions | some | tier ladder | M2 rubric |
| 62 | Feynman, Tips on Physics | 2005 | none | lecture IS the hint | worked with dialogue | no | review exercises | rule 7 voice |
| 63 | Purcell & Morin, Electricity and Magnetism | 2013 | none | none | selected answers + solutions manual | some | chapter problems | rule 8 |
| 64 | University of Chicago, Graduate Problems in Physics | 1963 | exam order | none | full solutions | no | exam bank | M3 |
| 65 | IPhO compilations (official volumes) | 1967+ | tier marks | none | full official solutions | no | exam papers | M3, provenance line |
| 66 | Strelkov, El'tsin & Khaikin, Problems in Elementary Physics | 1960s | unmarked | none | numeric answers | no | banks | M3 |
| 67 | Wang & Ricardo, Competitive Physics | 2002 | escalating | none | full solutions | some | technique chapters | rule 6 |
| 68 | Pinsky, Problems in Physics | 1980 | unmarked | none | full solutions | some | puzzle families | pattern 5 |
| 69 | Halpern, 3000 Solved Problems in Physics | 1988 | topic groups | none | fully worked, indexed | no | solved bank | rule 7 route-before-result |
| 70 | The Cavendish Problems in Classical Physics | 1971 | tier order | none | numeric answers | no | escalating banks | rule 8 |

## Statistics and probability

| # | Book | Year | Difficulty | Hints | Answers | Traps | Ladders | Adopted |
|---|------|------|------------|-------|---------|-------|---------|---------|
| 71 | Feller, An Introduction to Probability Theory I | 1950 | unmarked | none | answers in back, many worked | yes, classic misreads | star families | rule 4 trap culture |
| 72 | Feller, ...Volume II | 1966 | same | none | same | yes | same | same |
| 73 | Mosteller, Fifty Challenging Problems in Probability | 1965 | unmarked | none | solutions with intuition post-mortems | yes, every problem | none | pattern 10, trap slot 5 |
| 74 | Grimmett & Stirzaker, One Thousand Exercises in Probability | 2001 | unmarked | hints for hard items | answers + full solutions split | some | chapter banks | rule 9 |
| 75 | Grimmett & Stirzaker, Probability and Random Processes | 2001 | unmarked | none | exercises w/ OC answers | no | chapter banks | M3 |
| 76 | Stirzaker, Stochastic Processes: Problems and Solutions | 2000 | unmarked | none | full solutions | some | chapter banks | M3 |
| 77 | Sveshnikov, Problems in Probability Theory... | 1968 | graded | answers, some outlines | numeric + outlines | no | banks | M3 |
| 78 | Shiryaev, Problems in Probability | 2012 | unmarked | none | full solutions | some | chapter banks | rule 7 |
| 79 | Sevastyanov, Chistyakov & Zubkov, Problems in Probability Theory | 1985 | unmarked | none | answers + solutions | no | banks | M3 |
| 80 | Szekely, Paradoxes in Probability Theory and Statistics | 1986 | none | none | paradox resolutions | every item is a paradox | none | pattern 10 |
| 81 | Winkler, Mathematical Puzzles: A Connoisseur's Collection | 2004 | none | none | solutions with extensions | yes, the good ones mislead | none | pattern 10 |
| 82 | Winkler, Mathematical Mind-Benders | 2007 | none | none | solutions with extensions | yes | none | same |
| 83 | Winkler, Mathematical Puzzles (omnibus) | 2021 | none | none | solutions with extensions | yes | none | same |
| 84 | Nahin, Duelling Idiots and Other Probability Puzzlers | 2000 | none | none | solutions + Monte Carlo code appendices | yes | none | rule 8 simulation hook |
| 85 | Nahin, Will You Be Alive 10 Years from Now? | 2013 | none | none | solutions + simulation | yes | none | same |
| 86 | DasGupta, Fundamentals of Probability: A First Course | 2010 | unmarked | none | worked solutions | some | chapter banks | M3 |
| 87 | Ross, A First Course in Probability | 1976 | unmarked | none | answers to odd-numbered | no | massive banks | M3 |
| 88 | Ross, Introduction to Probability Models | 1975 | unmarked | none | answers to selected | no | banks | M3 |
| 89 | Casella & Berger, Statistical Inference | 1990 | unmarked | none | selected solutions manual | no | theory-ordered banks | M3 |
| 90 | DeGroot & Schervish, Probability and Statistics | 2012 | unmarked | none | answers to selected | no | banks | M3 |
| 91 | Hald, A History of Probability and Statistics | 1990 | none | none | historical solutions | no | chronology | provenance line |
| 92 | Karlin & Taylor, A First Course in Stochastic Processes | 1975 | unmarked | none | answers + some worked | no | chapter banks | M3 |
| 93 | Capinski & Kopp, Measure, Integral and Probability | 1999 | unmarked | none | full solutions | no | chapter banks | rule 7 |
| 94 | Grimmett & Welsh, Probability: An Introduction | 1986 | unmarked | none | answers + solutions | no | banks | M3 |
| 95 | Jacod & Protter, Probability Essentials | 2004 | unmarked | none | full solutions | no | theorem banks | slot 6 |
| 96 | Uspensky, Introduction to Mathematical Probability | 1937 | none | none | worked in-text | yes, Bertrand-class paradoxes | none | pattern 10 |
| 97 | Stoyanov, Counterexamples in Probability | 1987 | none | none | counterexamples | the book IS counterexamples | none | trap slot 5 |
| 98 | Gelman & Nolan, Teaching Statistics: A Bag of Tricks | 2002 | none | teaching notes | class problems with discussion | some | teaching sequences | P1 |
| 99 | Blitzstein & Hwang, Introduction to Probability | 2015 | none | none | selected solutions online, rest in manual | some | chapter ladders + Rest Stop puzzles | rule 6, P4 |
| 100 | Blom, Holst & Sandell, Problems and Snapshots from the World of Probability | 1994 | none | none | full solution snapshots | yes | thematic snapshots | M1 remark |

## Synthesis: what the corpus agrees on

Counting the table's conventions across the hundred rows:

- **Difficulty marking** appears in 31 of 100 books, in four styles:
  star glyphs (Morin, 200 Puzzling, Kalda), numeric ratings
  (Concrete Mathematics 1-50 scale, TAOCP 00-50), named tiers (Japan
  Physics Olympiad Basic/Advanced), and position-implied (Putnam
  A-1/B-6, escalating banks). Two of the four styles include *time
  cost* alongside conceptual depth. Verdict: the corpus supports
  mandatory marking with a defined rubric, not optional marking. This
  upgrades the v1.1 difficulty section to rule 10.

- **Hint architecture** appears in 24 of 100 books, in three
  architectures: the *split section* (hints and solutions printed
  separately: Polya-Szego, Lovasz, Squires, Grimmett-Stirzaker), the
  *graduated depth* (Yaglom's three-level hints, Halmos's Socratic
  prompts), and *no hints at all* (the majority, notably every exam
  bank). No book puts the hint on the same page as the problem except
  Halmos, whose prompts are the pedagogy. Verdict: the two-stage
  disclosure upgrades to three stages (nudge, route, solution), and
  QC ladders owe a nudge on their two hardest slots.

- **Answer style** clusters into four camps: numeric answer keys with
  no routes (Irodov, Demidovich, Feller's back: 22 books), full
  solutions (Kaczor-Nowak, Lim, Ross: 41 books), solutions with
  generalising remarks (200 Puzzling, Tao, Yaglom's USSR book: 12
  books), and counterexample-or-paradox collections (Stoyanov,
  Szekely, Arnold: 7 books). The remark camp is the smallest and the
  strongest teaching convention: its members are the books people
  reread. Verdict: rule 7 stays (argument answers), and problem-set
  solutions adopt the closing remark.

- **Trap culture** is deliberately present in 18 of 100 books, and it
  correlates strongly with the books' reputation for *teaching
  judgment* rather than technique: Mosteller, Feller, Winkler,
  Szekely, Stoyanov, Krotov, 200 Puzzling, Arnold. Books without
  traps are exercise banks; books with traps are teacher books.
  Verdict: rule 4's trap requirement is the single most corpus-
  supported rule, and the trap's answer owes the wrong path a name.

- **Problem families** (one scenario or technique escalated across
  many problems) versus **banks** (independent problems at constant
  difficulty) split roughly 30/70, but the family books dominate the
  "best problem set ever written" conversations: Kaczor-Nowak,
  Kalda, Morin, Engel, Concrete Mathematics's spirals. Verdict: rule
  6 (ladder, not list) matches the corpus's high end, and problem-set
  pages owe at least one family (Morin's phenomenon ladder, P4).

- **Provenance** (attributing each problem to its origin) is practice
  in the olympiad tradition (IPhO volumes, exam-source Lim series)
  and rare elsewhere. Verdict: adopted as a light rule for adapted
  problems: name the source, date the tradition.

- **Verification** varies: numeric-key books verify by comparison
  (Irodov), Concrete Mathematics verifies by full answer, simulation
  books verify by Monte Carlo appendix (Nahin), and most provide no
  verification at all. The strongest verification convention is
  Nahin's: the answer plus an independent computational check.
  Verdict: rule 8's hook taxonomy widens to include an estimate,
  dimension check, limiting case, known exact value, or independent
  computation.

## What the corpus rejects

- **Unmarked difficulty at scale**: every bank that grew to a
  thousand problems (Demidovich, Savchenko, Ross) became harder to
  enter without difficulty marks. The unmarked tradition belongs to
  small curated sets. Since our ladders are small, unmarked is
  survivable; since our course is 78 chapters deep, marking is
  mandatory.

- **Answers-only books** (numeric keys with no routes: Irodov,
  Savchenko, Saraeva) are famous as *tests*, not teachers. Our QC
  ladders are teachers. Rule 7 (answers are arguments) is the line
  between the two genres, and the corpus's most-recommended books are
  all on the argument side.

- **Hints on the problem's page**: only Halmos dares, and Halmos's
  problems *are* Socratic dialogues. The split-section tradition
  exists because an accidental glance at a hint can spoil a problem;
  in static web pages the spoiler mechanism is the split section.
  Our spoiler discipline matches the corpus.

## Feeding the standard

The table feeds standard.md v1.2.0 and patterns.md as follows:

1. Rule 8 widened: the estimate joins the verification-hook taxonomy
   (Krotov, Nahin, Concrete Mathematics).
2. New rule 9: graduated hints, three stages, spoiler-enforced
   (Polya-Szego, Yaglom, Lovasz, Kalda).
3. New rule 10: difficulty marking mandatory with the rubric
   (Morin, Concrete Mathematics, Japan Physics Olympiad).
4. New rule 11: provenance line for adapted problems (olympiad
   tradition, exam-source books).
5. New rule 12: the closing remark on problem-set solutions
   (200 Puzzling, Tao, Mathematical Miniatures).
6. New anti-pattern 9: the hintless cliff, a (H) item with no nudge.
7. patterns.md gains P1-P4: problem families, difficulty-and-time
   ratings, the closing remark, provenance. Each cites the table's
   strongest exemplars.
