# NU SCAI BSc in Artificial Intelligence - Course Catalog

Knowledge base for the ISSAI skill suite. Source: *Bachelor of Science in Artificial
Intelligence - Program Specification Report* (NU School of Computing and Artificial
Intelligence, in partnership with The Hong Kong Polytechnic University; effective Fall
2027). Skills using this file: `issai-socratic-tutor`, `issai-exam-drill`,
`issai-project-coach`, `issai-lesson-author`.

How to use this file: find the course entry the user named (or the topic's courses),
read its Covers / CLOs / Tutor subskills, then run the skill as written. "Tutor
subskills" are ready-made entries for the tutor's skill map. Prerequisites marked (inf)
are inferred from course descriptions and level, not stated in the spec; the only
prerequisite the spec states explicitly is MATH 162 for MATH 321.

## Program facts

- 240 ECTS, 4 years full-time, on campus. Award: NU BSc AI; or double degree via the
  2+2 route (Years 3-4 at PolyU, 62 PolyU credits = 124 ECTS, NU + PolyU BSc (Hons)).
- Common curriculum (all students, Years 1-2, 120 ECTS): NU Undergraduate Common Core
  (UCCC, 54 ECTS; +6 ECTS EAP only if IELTS < 6.5) + Mathematics/Computing/AI
  foundations (66 ECTS) - the Years 1-2 block below.
- NU completion route (Years 3-4, +120 ECTS): Major Core block below, 24 ECTS of
  technical electives (SCAI/CSCI/MATH/ROBT list below), 6 ECTS general elective (any NU
  course level 200+), Research component (CSCI 307 + SCAI 408 + SCAI 409).
- Choice of route is made in Spring of Year 2. Graduation needs CGPA >= 2.00.
- Progression in one line: foundations (Y1-2) -> specialized AI methods and larger,
  less structured problems (Y3) -> integration, specialization, independent judgment,
  open-ended problems, senior project (Y4).
- Ethical, responsible, secure, and socially beneficial AI is integrated program-wide;
  every advanced course's outcomes include evaluation under bias, privacy, robustness,
  and societal-impact considerations. Treat these as examinable content, not decoration.

## Progression map (tutoring order and prerequisites)

    MATH 161 Calc I -> MATH 162 Calc II -> MATH 263 Calc III
    MATH 162 Calc II -> MATH 321 Probability (stated prereq) -> MATH 322 Math Stats (inf)
                                                            \-> MATH 425 Stochastic (inf)
    MATH 161/162 -> MATH 274 ODEs (inf)
    CSCI 151 Programming -> CSCI 152 Data Structures (inf)
        CSCI 152 -> CSCI 341 Databases (inf), CSCI 270 Algorithms (inf),
                    CSCI 333 Networks (inf), CSCI 361 Soft. Eng. (inf), CSCI 390 AI (inf)
        CSCI 390 + MATH 273 + MATH 321 -> CSCI 494 Deep Learning (inf)
            CSCI 494 -> CSCI 496 Generative AI (inf)
        SCAI 220 Intro AI/Stats/Data -> SCAI 305 Machine Vision (inf)
        CSCI 390/494 -> SCAI 401 Agentic AI (inf)
    CSCI 307 Research Methods -> SCAI 408 Senior Project I -> SCAI 409 Senior Project II

Years 1-2 core is designed so students can choose their route without losing progress;
Years 3-4 differ by route (the PolyU subject list is a separate PolyU document).

---

## Block: NU Major Core, Years 1-2 (with UCCC, the common 120 ECTS)

### CSCI 151 - Programming for Scientists and Engineers
ECTS 8. Imperative programming in C: syntax, control structures, loops, functions,
recursion, structs, arrays, libraries, multi-file programs; pointers and memory
management; searching and sorting; modern software development tools.
CLOs: write and explain small-to-mid-size structured C programs; write and analyze
recursive functions; identify/compare and implement common searching and sorting
algorithms in C; use pointers and memory management and explain code using them; use
modern development tools and methods.
Tutor subskills: C syntax & control flow · functions & decomposition · arrays & structs ·
pointers & memory management · recursion (write + analyze) · searching & sorting in C ·
multi-file programs, libraries, build tools · reading/debugging others' C code

### MATH 161 - Calculus I
ECTS 8. Limits and continuity; differentiation of polynomial, rational, trig, log,
exponential, algebraic functions; graph sketching (asymptotes, critical points,
monotonicity, concavity); max/min and related rates; Riemann sums and the Fundamental
Theorem of Calculus; arc length and area between curves; l'Hopital's rule.
CLOs: apply limit definition and differentiation rules; sketch graphs from derivative
information; solve applied max/min and related-rate problems; compute integrals via
Riemann sums and FTC; apply integration to arc lengths and areas; evaluate
indeterminate forms with l'Hopital.
Tutor subskills: limits & continuity · differentiation rules · curve sketching ·
optimization & related rates · Riemann sums & FTC · areas & arc length · l'Hopital

### MATH 273 - Linear Algebra with Applications
ECTS 8. Matrices and vectors: systems of linear equations via row reduction, invertible
matrices, linear transformations, determinants, eigenvalues/eigenvectors, vector spaces
and subspaces, linear independence, basis and coordinates, inner product, norm,
orthogonal bases, Gram-Schmidt, similarity, quadratic forms; diagonalization.
CLOs: employ row reduction to solve systems; construct linear problems in matrix form;
apply finite-dimensional vector space theory (subspaces, basis, linear transformations,
Gram-Schmidt); solve eigenvalue problems and apply diagonalization.
Tutor subskills: row reduction & linear systems · matrix algebra & inverses ·
determinants · vector spaces, subspaces, basis · linear transformations · inner
products, orthogonality, Gram-Schmidt · eigenvalues, eigenvectors, diagonalization ·
quadratic forms. Why it matters downstream: PCA, embeddings, transformers, graphics.

### MATH 162 - Calculus II
ECTS 8. Transcendental functions; advanced integration techniques; indeterminate forms;
improper integrals; area/arc length in polar coordinates; infinite series, convergence,
power series, Taylor's theorem; first-order ODEs (separation of variables, integrating
factors); conics; parametric curves.
CLOs: integrate functions with elementary antiderivatives; use integrals for areas and
volumes; solve first-order ODEs; analyze convergence of absolute/alternating series;
know and derive Maclaurin expansions and intervals of convergence; work with parametric
and polar curves; identify conics.
Tutor subskills: integration techniques · improper integrals · series & convergence
tests · Taylor/Maclaurin series · first-order ODEs · polar & parametric curves · conics

### MATH 263 - Calculus III
ECTS 8. Third calculus course: three-dimensional space and vectors; vector-valued
functions; partial derivatives; multiple integrals; topics in vector calculus.
CLOs: compute limits, derivatives, and integrals of multivariate and vector-valued
functions; explain the geometrical meaning of the concepts; apply Green's and Stokes'
theorems in simple settings; examine simple real-world extreme value problems; apply
transform rules for change of coordinates.
Tutor subskills: vectors & 3D space · vector-valued functions · partial derivatives &
gradient · extreme value problems · multiple integrals · change of coordinates · Green's
& Stokes' theorems. Why it matters downstream: gradients and the chain rule in CSCI 494.

### CSCI 152 - Performance and Data Structures
ECTS 8. Abstract data types (stacks, queues, maps, sets) in C++: arrays vs dynamically
linked structures, binary search trees, hash tables; pros/cons of representations;
performance analysis and scalability as data grows; limits of computability;
component-based design: encapsulation, data hiding, invariants; writing readable C++.
CLOs: articulate ADTs and implement them in C++ with arrays and linked structures;
apply ADTs for information storage/retrieval; analyze and quantify relative performance
of structures/algorithms and their scalability; develop and test structures with
component-based software engineering techniques; apply encapsulation, data hiding,
invariants; write C++ others can read, understand, modify.
Tutor subskills: ADTs (stack, queue, set, map) · arrays vs linked lists · binary search
trees · hash tables · complexity & scalability analysis · C++ classes, encapsulation,
invariants · choosing a structure for a problem · testing component-based code

### MATH 251 - Discrete Mathematics
ECTS 6. Logic and proof; induction and recursion; sets; combinatorics; number theory;
algorithms; graph theory; writing precise mathematical statements and proofs.
CLOs: describe and analyze logical expressions; apply elementary set theory; produce
elementary proofs by different methods; solve problems in number theory, combinatorics,
graph theory.
Tutor subskills: propositional & predicate logic · proof techniques (direct, contra,
induction) · sets & functions · combinatorics & counting · number theory basics ·
graphs & trees · induction & recursion. Feeds: algorithms, AI search, proofs of
correctness.

### MATH 321 - Probability  [prereq: MATH 162 - stated in spec]
ECTS 6. Foundations of probability: counting techniques; conditional probability and
Bayes' theorem; independence; discrete and continuous random variables; Bernoulli,
binomial, geometric, Poisson, uniform, Gamma, exponential, normal distributions;
expectation, variance, covariance, correlation; moment generating functions; variable
transformations; order statistics; multivariate distributions; Law of Large Numbers;
Central Limit Theorem; applications to engineering/communications problems.
CLOs: use counting to compute conditional probabilities directly and via Bayes, check
independence; work with discrete and continuous RVs and the named distributions;
compute expectation/variance/covariance/correlation, MGFs, transformations, order
statistics; apply probability to applied engineering problems, discrete and continuous.
Tutor subskills: counting & combinatorics · conditional probability & Bayes · discrete
distributions · continuous distributions · expectation, variance, covariance · MGFs &
transforms · LLN & CLT. The statistical backbone of everything ML in this program.

### CSCI 341 - Database Systems
ECTS 6. First DBMS course: storage media characteristics, sequential files, external
sorting, indexing (multilevel, B+trees), hashing; database design; ER/EER modeling;
relational model and constraints; SQL (creation, maintenance, aggregation, views,
reports); normalization to 3NF and functional dependencies; query optimization;
transactions; NoSQL introduction; building a database application.
CLOs: define DBMS characteristics; model real-world systems with (E)ER diagrams from a
requirements spec; explain the relational model and constraints; analyze/modify/create
relational schemas; apply functional dependencies and normalization to 3NF; explain
physical storage and indexing; use SQL for creation, maintenance, aggregation, views,
manipulation, reports; explain transactions; design and implement a DB application;
relate NoSQL to the relational model.
Tutor subskills: ER/EER modeling from requirements · relational model & constraints ·
SQL: queries, aggregation, views · functional dependencies & normalization to 3NF ·
indexes, B+trees, hashing · transactions · query optimization basics · NoSQL vs
relational

### SCAI 220 - Introduction to AI, Statistics and Data Analytics (TBA)
ECTS 6. Python-based foundations of AI, statistical reasoning, and data analytics: data
collection and preprocessing; exploratory analysis and visualization; descriptive and
inferential statistics; intelligent agents, search, knowledge representation, data-driven
reasoning; introductory supervised and unsupervised learning; validation,
regularization, evaluation; uncertainty and limitations; bias, privacy, reproducibility,
responsible AI.
CLOs: collect, preprocess, analyze, visualize datasets; apply descriptive and inferential
statistics; explain fundamental AI concepts and formulate problems using agents, search,
knowledge representation, data-driven reasoning; develop and compare introductory
supervised/unsupervised models with appropriate validation, regularization, evaluation;
conduct and communicate a reproducible data investigation interpreting uncertainty and
limitations, addressing bias, privacy, accessibility, environmental and societal impact.
Tutor subskills: Python data tooling (pandas/numpy/matplotlib) · EDA & visualization ·
descriptive statistics · inferential statistics & hypothesis tests · agents, search &
knowledge representation · supervised learning intro (train/validate/test,
regularization) · unsupervised learning intro · reproducibility, bias & responsible AI

---

## Block: NU Major Core, Years 3-4 (NU completion route)

### CSCI 333 - Computer Networks
ECTS 6. All layers of the TCP/IP stack: transmission media, error detection/correction,
flow control, multiplexing; WANs (circuit vs packet switching, routing, congestion
control); LANs (Ethernet, IEEE 802.11, CSMA and variants); IPv6, internet routing, TCP
and UDP; application protocols (HTTP, FTP, POP, SMTP, DNS, P2P, client/server); socket
programming in Java and Python; network security: public/secret-key cryptography,
authentication, SSL, IPSec.
CLOs: define data communication concepts; develop WAN and LAN concepts and analyze or
create them; describe internetworking principles (IPv6, routing, TCP/UDP); design and
implement simple networked applications using sockets in Java and Python.
Tutor subskills: layered models & the TCP/IP stack · error detection & flow control ·
Ethernet, CSMA variants, 802.11 · IP addressing, IPv6, routing · TCP vs UDP behavior ·
congestion control · socket programming (build a client/server) · crypto, SSL, IPSec
basics

### CSCI 390 - Artificial Intelligence
ECTS 6. Principles of AI: tree and graph search, adversarial games, constraint
satisfaction (formulation and solving strategies), local search algorithms, Bayesian
networks and Bayesian reasoning, temporal probabilistic models, introduction to machine
learning and result validation; knowledge representation; expert systems; NLP, vision
and robotics as application areas; heuristics for real-world problems; Python.
CLOs: explain formulation/solving strategies for search, games, CSPs, local algorithms,
Bayesian networks, temporal probabilistic models, intro ML and validation; implement the
data structures agents need and formulate heuristics for real-world problems; evaluate
and measure agent performance and improve it; develop and test datasets sampled from an
environment; prepare for advanced ML/probabilistic/applied AI courses.
Tutor subskills: uninformed & informed (A*) search · adversarial search & games · CSPs
& constraint propagation · local search · Bayesian networks & reasoning · temporal
probabilistic models · intro ML & validation · agent data structures & heuristics

### CSCI 344 - Data Mining and Decision Support
ECTS 6. Data-mining techniques: preprocessing, data-mining primitives, association
rules, decision trees, cluster analysis, classification and machine learning, data
visualization, data warehousing; applications across domains with attention to
algorithm selection; ethical and philosophical implications.
CLOs: appraise supervised and unsupervised algorithms and select appropriately for a
problem; assess data-mining efficacy quantitatively; write effective software/scripts to
process datasets (individual and team work); articulate ethical implications of data
mining.
Tutor subskills: preprocessing & feature preparation · association rules · decision
trees · clustering (k-means & beyond) · classification & algorithm selection ·
quantitative evaluation · visualization & warehousing · ethics of data mining

### CSCI 361 - Software Engineering
ECTS 6. Software lifecycle and process models (waterfall, agile); requirements
engineering; use case models and SRS; object-oriented design and design patterns;
implementation; testing levels (unit to acceptance); fault tolerance and recovery;
project management and planning; quality management, maintenance, evolution; ethics in
software systems; team project.
CLOs: explain lifecycle and compare process models; demonstrate development practices in
a medium-sized team project; use version control, unit testing frameworks, build tools;
produce use case model and SRS; apply OO design principles and patterns; write test
cases for non-trivial modules; discuss ethics; design fault-tolerant systems; apply PM
techniques; explain quality management and maintenance/evolution.
Tutor subskills: process models (waterfall vs agile) · requirements & use cases · OO
design & patterns · testing levels & test-case design · version control, unit tests,
build tools · fault tolerance & recovery · project planning · quality, maintenance,
evolution

### CSCI 393 - Introduction to Natural Language Processing
ECTS 6. Main approaches and methods in NLP from the 1950s to transformer-based neural
networks; tasks: machine translation, information retrieval, virtual assistants, and
common practical assignments; using existing tools and frameworks; designing, running,
analyzing, evaluating, and reporting NLP experiments.
CLOs: demonstrate knowledge of main NLP approaches and methods; apply existing tools and
frameworks to NLP tasks; design and perform NLP experiments and analyze, evaluate,
report results.
Tutor subskills: text processing & tokenization · classical NLP (n-grams, IR, MT pre-
neural) · word embeddings · transformers for language · task pipelines (classification,
MT, retrieval, assistants) · experiment design & evaluation (metrics, reporting) ·
tools/frameworks practice

### CSCI 494 - Deep Learning
ECTS 6. Fundamentals of deep learning: benefits/properties/challenges; ML and
optimization basics; logistic regression; gradient descent and stochastic gradient
descent; perceptron learning; multi-layer perceptrons; non-linearity in ANNs;
representational capacity; bias-variance dilemma; overfitting and generalization;
regularization; CNNs; restricted Boltzmann machines; deep recurrent networks and
sequence learning; attention mechanisms and the Transformer architecture; applications
to video pattern recognition, speech, NLP; designing DL architectures; proper DL
practices.
CLOs: develop DL solutions in Python with proper hyperparameters and optimization;
explain and apply logistic regression, gradient descent, regularization, CNNs, deep
RNNs, attention, Transformers; illustrate strengths/weaknesses of DL approaches;
critically select a DL approach for a domain and task.
Tutor subskills: logistic regression & loss surfaces · gradient/SGD & optimizers · MLPs
& non-linearity · bias-variance, overfitting, regularization · CNNs · RNNs & sequence
learning · attention & Transformers · architecture design & DL practice. Expected
background: CSCI 390, MATH 273, MATH 321 (inferred).

### CSCI 496 - Generative Artificial Intelligence
ECTS 6. Foundational principles and advanced concepts of generative models:
encoder-decoder architectures, contrastive learning, seq2seq, attention/transformer
mechanisms, diffusion models, specialized loss functions; BERT and GPT; large-scale
datasets; quantitative metrics and qualitative assessment; integrating current research;
hands-on projects in vision, speech, NLP, graph mining, RL, trustworthy ML; TensorFlow,
PyTorch, scikit-learn.
CLOs: demonstrate thorough understanding of generative-model principles and
architectures; apply DL architectures (encoder-decoder, diffusion, seq2seq, attention,
transformers, BERT, GPT); critically assess generative models with quantitative metrics
and qualitative insights for suitability; integrate current research findings and
methods; independently explore and integrate new tools and developments.
Tutor subskills: autoencoders & VAEs · encoder-decoder & seq2seq · attention & the
transformer family (BERT/GPT) · diffusion models · contrastive learning · loss functions
for generation · evaluation of generative models (FID/likelihood/human) · PyTorch/TensorFlow
practice. Expected background: CSCI 494 (inferred).

### SCAI 305 - Machine Vision and Intelligence (TBA)
ECTS 6. Enabling machines to perceive and interpret visual information: image
preprocessing, filtering and enhancement, geometric transformations, classical feature
extraction; ML models for image classification, object detection, segmentation,
tracking, video analysis, multimodal vision; evaluation with appropriate metrics;
uncertainty, robustness, dataset shift, computational efficiency, privacy, bias,
accessibility, performance across diverse user groups; team project.
CLOs: apply fundamental image-processing methods; design and implement machine-vision
models for classification, detection, segmentation, tracking, video/multimodal
analysis; evaluate machine-vision systems with appropriate metrics and research
evidence considering uncertainty, robustness, dataset shift, efficiency, privacy, bias,
accessibility; develop and communicate a research-informed solution via team project.
Tutor subskills: filtering & enhancement · geometric transformations · classical
features (edges, corners, descriptors) · image classification · detection &
segmentation · tracking & video · multimodal vision · evaluation: metrics, dataset
shift, robustness, bias. Expected background: SCAI 220 (inferred).

### SCAI 401 - Agentic Artificial Intelligence (TBA)
ECTS 6. Design, implementation, responsible deployment of agentic AI: LLM foundations
for agents - retrieval, grounding, memory, structured generation, tool use; goal
decomposition, planning, reasoning-action cycles, error recovery; single- and
multi-agent architectures, external-tool integration, coordination, human oversight;
assignments and system-building projects evaluating agents for effectiveness,
robustness, security, privacy, responsible autonomy.
CLOs: apply LLM concepts, retrieval, grounding, memory in agentic systems; design and
implement agents using planning, reasoning-action cycles, tools, error recovery;
develop single- and multi-agent systems integrating external tools and human oversight;
evaluate agentic systems for effectiveness, robustness, security, privacy, responsible
autonomy.
Tutor subskills: LLMs for agents: retrieval, grounding, memory · structured generation
& tool use · planning & goal decomposition · reasoning-action cycles & error recovery ·
single-agent architectures · multi-agent coordination & oversight · evaluating agents:
robustness, security, privacy · responsible autonomy. Expected background: CSCI 390 or
CSCI 494 (inferred).

### SCAI 402 - Big Data Analytics and Visualization (TBA)
ECTS 6. Architectures, technologies, analytical methods for large-scale heterogeneous
data: distributed storage and processing; scalable, reproducible, resource-efficient
pipelines with distributed frameworks; statistical, machine-learning, graph-analysis and
recommender methods on large datasets; visualization principles, dashboard development,
responsible communication of complex results; privacy, security, bias, ethical data use.
CLOs: explain architectures/technologies for storing and processing large-scale
heterogeneous data; design and implement scalable, reproducible, resource-efficient
pipelines using distributed frameworks; apply statistical/ML/graph/recommender methods
to large datasets; create and evaluate accessible visualizations and dashboards for
diverse audiences while addressing privacy, security, bias, responsible communication.
Tutor subskills: distributed storage & processing (MapReduce/Spark ideas) · scalable
reproducible pipelines · statistical & ML methods at scale · graph analytics ·
recommender systems · visualization principles & dashboards · resource efficiency &
cost · privacy, security, bias at scale. Expected background: SCAI 220 (inferred).

### SCAI 403 - Embodied and Physical Artificial Intelligence (TBA)
ECTS 6. AI systems that perceive, learn, reason, and act in the physical world:
embodied intelligence, perception-action loops, world models for physical agents; sensor
fusion, learned perception, planning, imitation learning, reinforcement learning;
simulation, synthetic data, sim-to-real transfer; performance, robustness, safety, human
interaction, energy/resource efficiency, accessibility, responsible deployment.
CLOs: explain embodied intelligence, perception-action loops, world models; apply sensor
fusion, learned perception, planning, imitation learning, RL; develop research-informed
embodied systems using simulation, synthetic data, sim-to-real; evaluate physical agents
for performance, robustness, safety, energy/resource efficiency, accessibility, human
interaction, responsible deployment.
Tutor subskills: perception-action loops & world models · sensor fusion · learned
perception · planning for physical agents · imitation learning · reinforcement learning
· simulation, synthetic data, sim-to-real · safety & responsible deployment. Expected
background: CSCI 390 (inferred).

---

## Block: Technical Electives, Years 3-4 (24 ECTS required from SCAI list; + 6 ECTS general elective)

### CSCI 231 - Computer Systems and Organization
ECTS 6. Design and organization of computing systems: instruction and data
representation, flow of control, system components; memory management, storage systems,
processor architectures, low-level programming.
CLOs: summarize how a computer is organized and designed; analyze systems/subsystems and
compare on performance and cost; explain how high-level languages execute on hardware;
program in assembly (MIPS/ARM ISA); summarize memory hierarchy and caching; integrate
into designing and evaluating a system.
Tutor subskills: data & instruction representation · assembly programming (MIPS/ARM) ·
processor architecture & control flow · memory hierarchy & caching · storage systems ·
performance vs cost analysis

### CSCI 235 - Programming Languages
ECTS 8. Major paradigms from theory to implementation: imperative, logical, functional,
object-oriented; coding assignments in each paradigm.
CLOs: develop programs in different languages with proper practice and style; summarize
and apply OO concepts (generics, inheritance, polymorphism); compare strengths and
weaknesses of languages; critically select an appropriate language for a task.
Tutor subskills: imperative vs functional vs logical vs OO · functional programming
(immutability, higher-order functions) · logic programming · OO: generics, inheritance,
polymorphism · language selection criteria

### CSCI 262 - Software Project Management
ECTS 6. Software project management: lifecycle, process models, requirements, design;
PMBOK; team organization and control, scheduling and tracking, risk analysis and
mitigation, quality assurance, management/complexity metrics, estimation; industry
tools; team exercises.
CLOs: describe the PM role and organizational structure; explain lifecycle and compare
waterfall/agile; demonstrate PM practices in a medium-sized team project; produce use
case model and SRS; estimate size, effort, schedule; plan and document project plans,
manage cost and schedule; assess and control risks; improve processes; evaluate
performance.
Tutor subskills: PM role & process models · planning, scheduling, tracking · estimation
(size, effort, schedule) · risk analysis & mitigation · quality assurance & metrics ·
team organization & control

### CSCI 270 - Algorithms
ECTS 6. Design strategies and analysis: searching and sorting; greedy algorithms;
divide-and-conquer; dynamic programming; recurrence relations; graph-based algorithms;
asymptotic and probabilistic analysis; computational intractability and NP-completeness.
CLOs: use big-O/big-Omega/big-Theta to bound time and space; use recurrence relations
for recursive algorithms; implement and discuss complexity of efficient
sorting/searching/hashing; solve problems with fundamental and intermediate graph
algorithms efficiently; explain and analyze string-processing algorithms; apply
divide-and-conquer, greedy, DP; explain NP-completeness/NP-hardness with examples.
Tutor subskills: asymptotic notation · recurrences · sorting & searching · hashing ·
graph algorithms (BFS/DFS, shortest paths, MST) · string algorithms · greedy · divide &
conquer · dynamic programming · NP-completeness. Expected background: CSCI 152, MATH
251 (inferred).

### CSCI 332 - Operating Systems
ECTS 6. Main OS components from the kernel: resource allocation, process scheduling,
memory management, filing systems, I/O device management, distributed systems,
multi-processor systems, synchronization, virtualization.
CLOs: use UNIX as user and developer; use a shell on the command line and in scripts;
read, analyze, explain complex C code; program with UNIX syscalls (file I/O, process and
thread management, IPC); design and develop systems-level C programs (multi-client
servers, cooperating processes); solve synchronization problems with proper techniques.
Tutor subskills: processes & scheduling · memory management · file systems · threads &
synchronization · IPC · UNIX syscalls & shell · virtualization. Expected background:
CSCI 151, CSCI 231 (inferred).

### CSCI 363 - Software Testing and Quality Assurance
ECTS 6. Fundamental testing and QA: development process, test-driven development; test
phases (unit, integration, system, acceptance); test-case generation, metrics, test
coverage, regression testing, mutation testing, mobile testing, agile testing; program
analysis (program-flow, data-flow), cyclomatic complexity, test prioritization; hands-on
exercises, small team projects, presentations.
CLOs: summarize societal benefits of testing; apply different testing strategies,
techniques, tools to software projects; explain SQA fundamentals, definitions,
objectives, activities; learn quality management components (quality metrics, quality
costs).
Tutor subskills: test levels (unit/integration/system/acceptance) · TDD · test-case
generation & coverage · regression & mutation testing · program flow/data-flow analysis
· cyclomatic complexity & prioritization · SQA metrics & costs

### CSCI 399 - Internship II
ECTS 6. Industry or research-based internship with supervised work and structured
reflection (weekly logs, final presentation); professional and technical skill
development.
CLOs: identify and carry out performance objectives set by the supervisor; develop
habits/attitudes for job success; assess own interests and abilities; reflect and assess
work via written weekly logs and a final presentation.
Tutor subskills: (practical course - use issai-project-coach for log writing and
reflection, not tutoring)

### CSCI 434 - Information Security
ECTS 6. Principles and practices of information security: software, OS, database and
cloud security; security concepts and services, access control, cryptography and PKI,
authentication, authorization, denial-of-service, IT security management and control.
CLOs: articulate key principles (confidentiality, integrity, availability); critique
strengths/weaknesses of security models including the CIA triad; describe incident
response and management; explain common and public-key cryptography; assess the role of
strategy, access control, policy; evaluate trends determining future cybersecurity.
Tutor subskills: CIA triad & security models · symmetric & public-key cryptography ·
PKI & authentication · access control & policy · incident response · OS/database/cloud
security · DoS and attacks. Expected background: CSCI 332 (inferred).

### CSCI 438 - Extended Reality
ECTS 6. Analysis, design, implementation, evaluation of XR experiences: 3D interaction
techniques, tracking systems, computer vision integration, ethics in immersive
technologies; HCI, usability, UX for immersive apps in education, healthcare, training,
industry.
CLOs: analyze emerging XR technologies, CV integration, ethical considerations, societal
applications; evaluate XR applications with performance metrics and usability methods;
develop and prototype interactive XR applications; explain XR fundamentals (VR, AR, MR),
technologies, hardware, interaction paradigms; design user-centered XR interfaces with
HCI/usability/accessibility/immersion principles.
Tutor subskills: VR/AR/MR concepts & hardware · 3D interaction techniques · tracking
systems · CV integration in XR · HCI & usability for immersive apps · prototyping &
evaluation · ethics & societal impact

### CSCI 447 - Machine Learning: Theory and Practice
ECTS 6. Variety of ML algorithms with emphasis on the theoretical basis: deriving
commonly used methods mathematically from first principles; implementing ML techniques
from scratch in Python during coding tutorials; practical applications.
CLOs: apply proper mathematical techniques to the ML task; derive a range of ML
techniques from first principles; explain and defend theoretical basis and assumptions;
implement ML techniques from scratch in Python; identify appropriate techniques for a
given dataset; validate approaches (e.g., cross-validation); explain the bias-variance
trade-off (overfitting/underfitting).
Tutor subskills: derivations from first principles (linear & logistic regression,
regularization) · implementing ML from scratch in Python · assumptions behind methods ·
model selection for a dataset · cross-validation · bias-variance trade-off. Expected
background: MATH 273, MATH 321, CSCI 390 (inferred). Pairs with CSCI 494: 447 = theory +
from-scratch, 494 = deep architectures.

### MATH 274 - Introduction to Differential Equations
ECTS 6. First-order ODEs; mathematical models and numerical methods; linear systems and
matrices; higher-order linear ODEs; linear systems of ODEs; Laplace transform methods.
CLOs: classify ODEs; solve linear and some nonlinear first-order ODEs; solve systems of
first-order linear ODEs; describe general behavior of solutions; model real-world
problems with ODEs; employ Laplace transforms for linear IVPs.
Tutor subskills: first-order ODEs (separable, linear) · modeling with ODEs · numerical
methods basics · linear systems of ODEs · higher-order linear ODEs · Laplace transforms

### MATH 322 - Mathematical Statistics
ECTS 6. Continues from Probability: point estimation, method of moments, maximum
likelihood estimation, unbiasedness, consistency, sampling distributions, confidence
intervals, hypothesis testing, power of tests; categorical data inference if time
permits.
CLOs: understand probability vs likelihood and compute MLEs; compute confidence
intervals; use NHST to test significance and compute p-values; apply z-test, t-test
(one/two sample), chi-squared test.
Tutor subskills: estimators: bias, consistency · method of moments · maximum likelihood
· sampling distributions · confidence intervals · hypothesis testing & power · z/t/
chi-squared tests. Expected background: MATH 321 (stated implicitly: "starts where
Probability ends").

### MATH 411 - Linear Programming
ECTS 6. Optimization with linear objectives and constraints: formulation of real-life
problems as LPs; geometric interpretation; simplex, ellipsoid (if time), interior point
methods; duality theory and sensitivity analysis; integer programming, robust
optimization, semidefinite programming (if time), LP relaxation.
CLOs (spec cites Bloom's levels): solve small-dimensional LP/integer problems without a
computer (Bloom 3); analyze LP solutions using fundamental techniques and general theory
(Bloom 4); recommend an effective strategy for a small-dimensional LP (Bloom 5); make
engaging video presentations of mathematical content (Bloom 3); practice giving and
receiving peer feedback on mathematical and computational tasks (Bloom 3).
Tutor subskills: LP formulation from real problems · geometry of LP (feasible regions,
vertices) · simplex method · duality & sensitivity analysis · integer programming & LP
relaxation · interior point ideas. Note: the spec explicitly maps outcomes to Bloom's
levels - hold the user to them.

### MATH 425 - Stochastic Processes
ECTS 6. Discrete-time Markov chains (Markov property, transition matrix/probabilities,
Chapman-Kolmogorov, state classification, long-time behavior); continuous-time Markov
chains (exponential random variables, lack of memory, Poisson processes, forward/
backward equations); Brownian motion; conditional expectation; applications.
CLOs: understand random walks; calculate conditional expectation; apply Markov chains in
probabilistic models; use Poisson processes in probabilistic models; formulate real-life
situations mathematically.
Tutor subskills: random walks · Markov property & transition matrices ·
Chapman-Kolmogorov & state classification · long-run behavior & stationarity · Poisson
processes · continuous-time Markov chains & forward/backward equations · Brownian
motion · conditional expectation. Expected background: MATH 321 (inferred).

### ROBT 308 - Industrial Automation
ECTS 6. Industrial automation and plants; programmable logic controllers (PLCs);
industrial sensors; industrial actuators; PLC programming languages; Human-Machine
Interaction.
CLOs: explain concepts, scope, applications of industrial automation; apply engineering
design principles to develop PLC programs in standard IEC 61131 languages; analyze roles
of sensors, actuators, networking protocols; use CODESYS and Siemens TIA Portal to
simulate, implement, test PLC and HMI systems with engineering judgment.
Tutor subskills: automation concepts & plant layout · PLC architecture · IEC 61131
languages (LD, FBD, ST, ...) · sensors & actuators · industrial networking · CODESYS /
TIA Portal practice · HMI design

### ROBT 414 - Human-Robot Interaction
ECTS 6. How humans and robots communicate, collaborate, coexist: social and physically
assistive robotics, child-robot interaction, human-robot collaboration, trust,
autonomy, human-aware AI; generative AI and embodied intelligence in HRI; ethical,
social, safety considerations; research paper discussions, debates, hands-on work with
robotic platforms.
CLOs: analyze current HRI concepts, methods, research approaches, application domains;
design, implement, evaluate complete HRI systems addressing ethical, safety, privacy,
social considerations; design and conduct HRI experiments, analyze/interpret data, draw
evidence-based conclusions; work in teams to develop HRI solutions, communicate design
decisions and results, justify technical and user-centered choices.
Tutor subskills: HRI concepts & research landscape · social & assistive robotics ·
trust & autonomy · experiment design for HRI studies · ethics, safety, privacy in HRI ·
team communication & justification of design choices

---

## Block: Research Component, Years 3-4 (NU route)

### CSCI 307 - Research Methods
ECTS 6. Core skills for conducting research investigations and communicating them
consistent with professional society guidelines and ethical practices.
CLOs: identify credible sources for high-impact research papers; summarize the technical
contributions of a scientific paper; compare and contrast approaches different
researchers used for a given technical problem; explain ethical and moral requirements
of conducting research; write a survey paper comparing and integrating concepts from
multiple sources.
Tutor subskills: finding credible sources · reading & summarizing papers · comparing
approaches across papers · research ethics · writing a survey paper. For coaching on
these deliverables use issai-project-coach.

### SCAI 408 - Senior Project I (TBA)
ECTS 6. First of two semesters: team project foundations - defining the problem and
objectives, reviewing literature and existing solutions, exploring approaches, initial
prototypes; ends with a written report (background, proposed solution, preliminary work,
plans).
CLOs: within a team, define a substantial AI problem including stakeholders,
requirements, constraints, measurable success criteria; review relevant literature,
technologies, datasets, existing solutions, and select appropriate AI methods; develop a
project plan and system design covering data, models, software/hardware architecture,
evaluation, risks, accessibility, sustainability, responsible-AI considerations;
implement an initial prototype and run preliminary experiments to assess feasibility;
communicate proposal, design, preliminary results via documentation, oral presentation,
prototype demonstration.
Tutor subskills: (coached, not tutored - see issai-project-coach)

### SCAI 409 - Senior Project II (TBA)
ECTS 6. Second semester: implementing, refining, testing, evaluating the solution;
addressing technical challenges; incorporating feedback; final comprehensive report;
presentation and demonstration.
CLOs: within a team, implement and integrate a complete AI-based solution with proper
software, data, and ML engineering practices; design and conduct a rigorous evaluation
against requirements and relevant baselines; analyze results, limitations, robustness,
accessibility, sustainability, ethical and societal implications and refine accordingly;
produce a technical paper and documentation covering methods, implementation, results,
reproducibility; demonstrate and defend via oral presentation, poster, working system.
Tutor subskills: (coached, not tutored - see issai-project-coach)

---

## Program Learning Outcomes (PLOs)

1. Analyze a complex computing problem and apply principles of computing and other
   relevant disciplines to identify solutions.
2. Design, implement, and evaluate computing-based solutions that meet specified
   requirements and constraints.
3. Communicate effectively in a variety of professional contexts.
4. Recognize professional responsibilities and make informed judgments in computing
   practice based on legal and ethical principles.
5. Function effectively as a member or leader of a team working toward shared objectives.
6. Apply artificial intelligence theories, models, and techniques to design and
   implement solutions to complex problems.

Delivery is spread across courses (e.g., PLO6 is delivered by the math sequence, CSCI
344/390/393/494/496, and all SCAI courses; PLO4 by CSCI 307/344/361/393/496, the SCAI
courses, and the senior project). Assessment strategies program-wide: examination, quiz,
final paper, presentation, report.
