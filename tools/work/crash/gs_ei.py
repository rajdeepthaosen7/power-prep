from gs_lib import Q
EI = ("general-studies", "01-emotional-intelligence")
G = "APGCLGS-2023"
A = "AEGCLGS-2023"

def P(code, n, topic, stem, opts, ans, why, also, trap=None):
    sol = f"**Idea:** {why}" + (f"\n\n**Trap:** {trap}" if trap else "") + f"\n\n**Also remember:** {also}"
    return Q(EI, f"{code.lower().replace('gs-2023','-gs-2023')}-{n}", topic, [(code, n, 1)], stem, opts, ans, sol)

# ---------------- APGCL 2023 Paper II, Q51-75 ----------------
P(G, 51, "gs-ei-brain", "In refining Cannon's work, which of the following are people's reaction to threat?",
  ["Fight, flight, fumble, fix", "Fight, flight, forget, fix", "Fight, flight, freeze, fawn", "Fight, flight, freeze, fumble"], "C",
  "Walter Cannon's fight-or-flight was later widened to **fight, flight, freeze, fawn** (fawn = trying to please the threat).",
  "freeze = going still; fawn = appeasing.")
P(G, 52, "gs-ei-models", "Mixed models of emotional intelligence combine mental capacity with",
  ["intelligence quotient", "personality traits", "intrinsic motivation", "learned behaviour"], "B",
  "Mixed models (Goleman, Bar-On) mix emotional **abilities** with **personality traits**.",
  "ability model = pure abilities (MSCEIT); trait model = self-perceived traits (Petrides).")
P(G, 53, "gs-ei-models", "Which of the following models of emotional intelligence is specifically designed for the workspace?",
  ["The Gregor model of EI", "The Jensen model of EI", "The Genos model of EI", "The Graham model of EI"], "C",
  "The **Genos** model (Palmer and Stough) was built for the workplace.",
  "the other three names are made up.")
P(G, 54, "gs-ei-brain", "The emotional flavour of dry facts is retained by",
  ["thalamus", "hippocampus", "amygdala", "hypothalamus"], "C",
  "Goleman: the hippocampus keeps the dry facts; the **amygdala** keeps their emotional flavour.",
  "amygdala hijack = emotion takes over before thinking.", trap="Hippocampus stores the facts themselves.")
P(G, 55, "gs-ei-models", "The Bar-On model comprises which of the following domains?",
  ["Self-awareness, assertiveness, independence, self-regard and self-actualization", "Stress tolerance, impulse control, optimism and happiness",
   "Stress management, intra-personal, inter-personal, adaptability and general mood", "Intra-personal, stress tolerance, assertiveness, optimism and empathy"], "C",
  "Bar-On's EQ-i has five composite scales: **intrapersonal, interpersonal, stress management, adaptability, general mood**.",
  "options A, B, D list sub-scales mixed up.")
P(G, 56, "gs-ei-models", "The MSCEIT is a unique tool, because",
  ["it has no right or wrong answers", "it is not a self-report measure, yet it has no right or wrong answers", "it has right or wrong answers", "it has no right or wrong answers but it is a self-report measure"], "C",
  "MSCEIT (Mayer–Salovey–Caruso) is an **ability (performance) test**: answers are scored as right or wrong, unlike self-report EI tools.",
  "MSCEIT measures the four branches: perceive, use, understand, manage.")
P(G, 57, "gs-ei-disorders", "The latest edition of DSM is",
  ["DSM-5-TR", "DSM-5-NR", "DSM-5-XB", "DSM-5-BR"], "A",
  "**DSM-5-TR** (text revision), published by the American Psychiatric Association in 2022.",
  "WHO's classification is ICD-11.")
P(G, 58, "gs-ei-disorders", "A disorder is a medical condition that may or may not give rise to a disability depending on its severity. This statement is",
  ["false", "true", "partially true", "None of the above"], "B",
  "A disorder becomes a disability only when it limits daily functioning, which depends on severity → **true**.",
  "disorder = condition; disability = resulting limitation.")
P(G, 59, "gs-ei-disorders", "Identify which is not a personality disorder.",
  ["Dependent personality disorder", "Schizophrenic disorder", "Avoidant personality disorder", "Histrionic personality disorder"], "B",
  "**Schizophrenia** is a psychotic disorder, not a personality disorder.",
  "schizoid and schizotypal ARE personality disorders (Cluster A).")
P(G, 60, "gs-ei-disorders", "The word 'spectrum' in autism spectrum disorder signifies",
  ["heterogeneity in the presentation and severity of symptoms", "childhood related fixed symptoms", "uniform symptoms detected in early childhood", "homogeneity in the severity of the symptoms"], "A",
  "Symptoms and severity vary widely from person to person → **heterogeneity**.",
  "ASD is a neurodevelopmental disorder (DSM-5).")
P(G, 61, "gs-ei-models", "Emotional intelligence",
  ["is unifactorial", "is bi-factorial", "is multifactorial", "has no factor"], "C",
  "EI is made of many abilities (perceiving, using, understanding, managing…) → **multifactorial**.",
  "Bar-On's model alone has five composites and fifteen sub-scales.")
P(G, 62, "gs-ei-models", "Emotional intelligence is the 'sine qua non' of leadership. This view was put forward by",
  ["David Caruso", "Daniel Goleman", "Peter Salovey", "John Mayer"], "B",
  "**Goleman** (HBR, 'What Makes a Leader', 1998) called EI the sine qua non (essential condition) of leadership.",
  "Salovey and Mayer coined EI (1990); Caruso co-authored the MSCEIT.")
P(G, 63, "gs-ei-disorders", "Cluster C of the personality disorders is best described as",
  ["odd and eccentric", "dramatic and emotional", "anxious and fearful", "erratic and volatile"], "C",
  "Cluster C (avoidant, dependent, obsessive-compulsive) = **anxious and fearful**.",
  "A = odd/eccentric; B = dramatic/emotional/erratic.")
P(G, 64, "gs-ei-intelligence", "According to Gardner's influential book, Frames of Mind, the kind of intelligence that will be displayed by Mallika Sarabhai is",
  ["fluid", "kinesthetic", "crystal", "spacial"], "B",
  "Mallika Sarabhai is a classical **dancer** → bodily-**kinesthetic** intelligence.",
  "fluid/crystallised are Cattell's terms, not Gardner's.")
P(G, 65, "gs-ei-intelligence", "Hot intelligence processes information pertaining to",
  ["verbal-propositional intelligence", "visual-spatial intelligence", "emotional well-being", "math intelligence"], "C",
  "Hot intelligences (Mayer) deal with information of personal and **emotional** significance.",
  "verbal, spatial and maths are 'cool' intelligences.")
P(G, 66, "gs-ei-intelligence", "The Big Five personality traits are",
  ["aggression, extraversion, agreeableness, openness, neuroticism", "conscientiousness, openness, aggression, neuroticism, humility",
   "extraversion, openness, neuroticism, agreeableness, conscientiousness", "conscientiousness, humility, openness, passive aggression, neuroticism"], "C",
  "OCEAN: **O**penness, **C**onscientiousness, **E**xtraversion, **A**greeableness, **N**euroticism.",
  "aggression and humility are not Big Five traits (humility is in the HEXACO model).")
P(G, 67, "gs-ei-models", "The mixed model of emotional intelligence comprises of two models. They are",
  ["Bar-On's model and Trait model", "Trait model and Goleman's performance model", "Bar-On's model and Goleman's performance model", "All of the above are incorrect"], "C",
  "The two classic mixed models: **Bar-On's** and **Goleman's** performance model.",
  "the trait model (Petrides) is a separate type.")
P(G, 68, "gs-ei-disorders", "Autism spectrum disorder and intellectual disability are the terms used interchangeably by a psychologist. This statement is",
  ["correct", "incorrect", "partially correct", "dependent on the context of use"], "B",
  "They are **different** neurodevelopmental conditions (they can occur together, but are not the same).",
  "ID = low intellectual and adaptive functioning; ASD = social-communication difficulty + repetitive behaviour.")
P(G, 70, "gs-ei-disorders", "Multiple personality disorder is now known as",
  ["dissociative identity disorder", "dissociative personality disorder", "multiple identity disorder", "dissociative fugue"], "A",
  "Renamed **dissociative identity disorder (DID)** in DSM-IV (1994).",
  "dissociative fugue = sudden travel with memory loss (now part of dissociative amnesia).")
P(G, 71, "gs-ei-intelligence", "A standardized test may be reliable but may not be valid. This statement is",
  ["correct", "incorrect", "partially correct", "dependent on the variable"], "A",
  "A test can give consistent results (reliable) while measuring the wrong thing (not valid) → **correct**.",
  "valid ⇒ reliable, but reliable ⇏ valid.")
P(G, 72, "gs-ei-work", "Differentiated from IQ, these skills rely much more on emotional intelligence, sometimes referred to as EI or EQ. These skills are known as",
  ["hard skills", "soft skills", "both hard and soft skills", "None of the above"], "B",
  "People skills (communication, teamwork) = **soft skills**.",
  "hard skills = technical, teachable skills.")
P(G, 75, "gs-ei-disorders", "Repetitive motor movements, lining up of toys, echolalia, flipping objects are the typical symptoms of",
  ["obsessive compulsive disorder", "autism spectrum disorder", "associative disorder", "Broca's aphasia"], "B",
  "Classic restricted, repetitive behaviours of **autism spectrum disorder**.",
  "echolalia = repeating others' words.")

# ---------------- AEGCL 2023 Paper II, Q26-50 ----------------
P(A, 26, "gs-ei-brain", "In an emotional upheaval, the 'homeostasis' is disturbed. The word 'homeostasis' implies",
  ["ability to think", "internal body environment", "reaction capacity", "external appearance"], "B",
  "Homeostasis = the steady **internal environment** of the body (temperature, heart rate…).",
  "strong emotion upsets it (stress response).")
P(A, 27, "gs-ei-brain", "According to Paul D. MacLean's Triune brain model, the limbic system is considered as the emotional brain. It consists of",
  ["amygdala and pineal gland", "hippocampus and pituitary gland", "amygdala and hippocampus", "pineal gland and pituitary gland"], "C",
  "The limbic system's key parts: **amygdala and hippocampus**.",
  "Triune brain = reptilian + limbic + neocortex.")
P(A, 30, "gs-ei-work", "The most powerful form of non-defensive listening is",
  ["empathy", "appreciation", "encouragement", "None of the above"], "A",
  "Listening to understand the other's feelings from their side = **empathy**.",
  "empathy = feeling with; sympathy = feeling for.")
P(A, 31, "gs-ei-brain", "\"They are of lower intensity, generally last for longer periods of time, may not be necessarily associated with a certain immediate cause.\" This describes",
  ["emotion", "feeling", "mood", "affect"], "C",
  "Low intensity + long lasting + no clear cause → **mood**.",
  "emotion = short, strong, clear cause.")
P(A, 32, "gs-ei-models", "Emotional intelligence can be measured using performance assessments that have a criterion of correctness. This idea of assessment is put forward by the",
  ["trait model", "ability model", "Both (A) and (B)", "Neither (A) nor (B)"], "B",
  "Performance tests with right/wrong answers (MSCEIT) belong to the **ability model**.",
  "trait model uses self-report.")
P(A, 33, "gs-ei-brain", "The term 'quotient' in emotional quotient (EQ) refers to",
  ["a trait", "an ability", "an amount", "a feeling"], "C",
  "A quotient is a **measured amount** (a score).",
  "IQ was originally mental age ÷ age × 100.")
P(A, 34, "gs-ei-brain", "Sohail is out of a long relationship; he feels he will always be alone. But he chose to step back and think about ways he and his partner did not match; he saw the loss differently. This is an example of",
  ["cognitive dissonance", "cognitive confluence", "cognitive pacification", "cognitive reframing"], "D",
  "Seeing the same event from a new angle = **cognitive reframing**.",
  "cognitive dissonance = discomfort from holding two conflicting beliefs.")
P(A, 35, "gs-ei-models", "Three of the following are the core competencies as put forward by the Genos model of emotional intelligence. Identify the correct one.",
  ["Positive influence, authenticity and self-management", "Empathy, optimism and resilience", "Self-awareness, time management and hope", "Effective listening, open mindedness and wisdom"], "A",
  "Genos competencies include **authenticity, self-management, positive influence** (with self-awareness, awareness of others, emotional reasoning, inspiring performance).",
  "Genos = the workplace EI model.")
P(A, 36, "gs-ei-intelligence", "\"While personality of children is assessed through self-report measures, emotional intelligence uses projective techniques.\" The above statement is",
  ["correct", "incorrect", "partially correct", "Depends on the assessor"], "B",
  "EI is measured by **self-report, ability tests (MSCEIT) or 360° ratings**, not projective tests → **incorrect**.",
  "projective tests: Rorschach, TAT.")
P(A, 37, "gs-ei-disorders", "The Diagnostic and Statistical Manual of Mental Disorders is reviewed and published by",
  ["American Psychological Association", "American Psychiatric Association", "World Health Organisation", "Rehabilitation Council of India"], "B",
  "DSM is published by the **American Psychiatric Association**.",
  "WHO publishes the ICD.", trap="The American Psychological Association (APA too!) publishes the APA style guide, not the DSM.")
P(A, 38, "gs-ei-disorders", "Pooja has been suffering from unstable emotional experiences with frequent mood changes. She has fears of falling apart and losing control. She also fears rejection and has engaged in dangerous, risky and potentially self-damaging activities. These symptoms along with chronic emptiness have been present for over 1 year. These symptoms match",
  ["dependent personality disorder", "avoidant personality disorder", "borderline personality disorder", "histrionic personality disorder"], "C",
  "Unstable mood, fear of rejection, risky self-damaging acts, chronic emptiness → **borderline** (Cluster B).",
  "histrionic = attention-seeking; avoidant = shy, fears criticism; dependent = needs to be cared for.")
P(A, 39, "gs-ei-models", "Bradberry and Greaves (2009) consider emotional intelligence and intelligence as compositions of a complete whole individual. Which among the following is the third missing piece?",
  ["Personality", "Emotion", "Motivation", "Problem solving"], "A",
  "*Emotional Intelligence 2.0*: a whole person = **IQ + EQ + personality**.",
  "IQ and personality are fairly fixed; EQ can be developed.")
P(A, 40, "gs-ei-work", "\"If the test of social skill is the ability to calm distressing emotions in others, then handling someone at the peak of rage is perhaps the ultimate measure of mastery.\" This statement is",
  ["true", "false", "partially true", "unrelated"], "A",
  "This is Goleman's own line about social skill → **true**.",
  "social skill = managing emotions in relationships.")
P(A, 41, "gs-ei-models", "\"Emotional intelligence is learned. Unlike IQ, which is essentially fixed within narrow parameters at birth, EQ can be developed and enhanced.\" This idea was put forward by",
  ["Ivan P. Pavlov", "James and Lange", "Glossop and Mitchell", "Reuven Bar-On"], "D",
  "Of the options, only **Reuven Bar-On** is an EI theorist; he stressed that EQ can be developed.",
  "Pavlov = classical conditioning; James–Lange = a theory of emotion.")
P(A, 42, "gs-ei-disorders", "According to DSM-5, intellectual disability, autism spectrum and attention deficit/hyperactivity disorder are termed as",
  ["neuro-anatomical disorder", "neuro-developmental disorder", "neuro-social disorder", "neuro-motor disorder"], "B",
  "They begin in the developmental period → **neurodevelopmental disorders**.",
  "learning and communication disorders are in the same group.")
P(A, 43, "gs-ei-work", "Most assessments of emotional intelligence use 360 degree ratings. A 360 degree rating implies",
  ["a rating tool used every day of the year", "a rating tool with 360 components", "a rating tool with arithmetic progression to assess behaviour", "a rating tool with feedback from all staff members around the person in the organisation"], "D",
  "Feedback from everyone around the person — boss, peers, juniors → **360°**.",
  "used in mixed-model EI tools (Goleman's ESCI).")
P(A, 44, "gs-ei-brain", "The emotional mind is childlike; it thinks everything in black and white with no shades of grey. This kind of thinking is also called",
  ["sectional thinking", "compartmental thinking", "biased thinking", "categorical thinking"], "D",
  "Goleman calls it **categorical thinking**.",
  "the rational mind sees shades of grey.")
P(A, 46, "gs-ei-brain", "Resilience is the ability to overcome a difficult situation and bounce back to life again. It is sometimes assessed through",
  ["vulnerability quotient", "adversity quotient", "emotional quotient", "intelligence quotient"], "B",
  "**Adversity quotient (AQ)** (Paul Stoltz) measures how well a person handles adversity.",
  "EQ = emotions; IQ = reasoning.")
P(A, 48, "gs-ei-work", "The Dark Triad personality traits can be toxic and damaging at workplace. The Dark Triad personality traits include",
  ["narcissism, psychopathy and Machiavellianism", "mistrust, masochism and depression", "gaslighting, manipulation and aggression", "pathological lying, secretive and apathy"], "A",
  "Dark Triad = **narcissism, Machiavellianism, psychopathy**.",
  "adding sadism gives the 'Dark Tetrad'.")
P(A, 49, "gs-ei-models", "Cooper and Sawaf put forth the four cornerstones of emotional intelligence at the executive level. It comprises of",
  ["emotional literacy, emotional fitness, emotional depth and emotional alchemy", "emotional fitness, emotional depth, emotional alchemy and emotional hardiness",
   "emotional depth, emotional alchemy, emotional hardiness and emotional flexibility", "emotional alchemy, emotional hardiness, emotional fitness and emotional depth"], "A",
  "*Executive EQ* (1997): **literacy, fitness, depth, alchemy**.",
  "'hardiness' and 'flexibility' are not cornerstones.")
