from gs_lib import Q
GR = ("general-studies", "02-english-grammar")
VO = ("general-studies", "03-english-vocabulary")
G = "APGCLGS-2023"
A = "AEGCLGS-2023"

def P(where, code, n, topic, stem, opts, ans, why, also, trap=None):
    sol = f"**Idea:** {why}" + (f"\n\n**Trap:** {trap}" if trap else "") + f"\n\n**Also remember:** {also}"
    return Q(where, f"{code.lower().replace('gs-2023','-gs-2023')}-{n}", topic, [(code, n, 1)], stem, opts, ans, sol)

# ---------------- APGCL 2023 Q1-25 ----------------
P(GR, G, 1, "gs-en-sentence", "Complete the sentence: Neeta failed to qualify in the examination because none of her answers was ___ to the question.",
  ["directive", "attended", "pertinent", "allusive"], "C",
  "An answer must be **pertinent** (relevant) to the question.", "pertinent to = relevant to.")
P(GR, G, 2, "gs-en-agreement-tense", "Complete the sentence: A pair of sharp scissors ___ on the table.",
  ["are lying", "is lying", "are laying", "is laying"], "B",
  "Subject = **a pair** (singular) → *is*; *lie* = rest (no object) → **is lying**.", "lay = put something down (needs an object).")
P(GR, G, 3, "gs-en-sentence", "Complete the sentence: The teacher was ___ by her students because she often ___ them for not working hard enough.",
  ["respected, taunted", "resented, rebuked", "disrespected, eulogized", "cherished, berated"], "B",
  "Scolding often (**rebuked**) makes students dislike her (**resented**); both blanks point the same way.", "eulogize = praise highly.")
P(GR, G, 4, "gs-en-sentence", "Complete the sentence: One ___ the new scheme is that it might actually ___ those applicants that it was intended to encourage.",
  ["feature of, attract", "problem with, induce", "highlight of, stimulate", "drawback of, daunt"], "D",
  "Putting off the very people it should encourage = **daunt**; that is a **drawback**.", "daunt = discourage.")
P(GR, G, 5, "gs-en-agreement-tense", "Improve the underlined part (shown in bold): Rita and Ravi are staying with some friends who **are owning** a farm.",
  ["will be owning", "own", "has been owning", "has owned"], "B",
  "*Own* is a **stative verb** — no -ing form: friends who **own** a farm.", "know, believe, belong, contain are stative too.")
P(GR, G, 6, "gs-en-conditionals", "Improve the underlined part (shown in bold): He **would surely assist me** if I had requested him to do so.",
  ["would have surely assisted me", "would surely assisted me", "will have surely assisted me", "will be assisting me"], "A",
  "If + **had** + V3 (third conditional) → **would have** + V3.", "second conditional: if + past → would + verb.")
P(GR, G, 7, "gs-en-prepositions", "Improve the underlined part (shown in bold): As soon as Gautam **arrived in home**, he knew that something was wrong.",
  ["arrived by home", "arrived home", "arrive home", "arrives at home"], "B",
  "*Home* after arrive/reach/go takes **no preposition**: arrived home.", "arrive at a place, arrive in a city.")
P(GR, G, 8, "gs-en-agreement-tense", "Improve the underlined part (shown in bold): The thief stole the cycle **which he bought yesterday**.",
  ["that he bought yesterday", "that he was bought yesterday", "that he has bought yesterday", "that he had bought yesterday"], "D",
  "Buying came **before** stealing → **past perfect**: that he **had bought**.", "the earlier of two past actions takes had + V3.")
P(GR, G, 9, "gs-en-sentence", "Rearrange: Our body takes in many toxins from — P: we eat, and we must have / Q: a process of purging these impurities / R: the atmosphere and the food",
  ["PQR", "RPQ", "QPR", "RQP"], "B",
  "from **the atmosphere and the food** (R) **we eat, and we must have** (P) **a process of purging these impurities** (Q).", "start with the part that fits the opening word.")
P(GR, G, 10, "gs-en-sentence", "Rearrange: The grocer — P: did not listen to protests of the customer / Q: who was in the habit of weighing less / R: whom he had cheated / S: with great audacity",
  ["PRSQ", "QSPR", "QPRS", "PQSR"], "C",
  "The grocer **who was in the habit of weighing less** (Q) **did not listen to protests of the customer** (P) **whom he had cheated** (R) **with great audacity** (S).", "'who' goes right after the noun it describes.")
P(GR, G, 11, "gs-en-sentence", "Rearrange: When it began to rain suddenly on the first day of January — P: to celebrate the new year / Q: we ran for shelter / R: to the neighbouring house / S: where many people had gathered",
  ["QRSP", "PSQR", "PRSQ", "QRPS"], "A",
  "we ran for shelter (Q) to the neighbouring house (R) where many people had gathered (S) to celebrate the new year (P).", "'where' follows the place it describes.")
P(GR, G, 12, "gs-en-conditionals", "Find the part with the error: Had you not (A) / reached in time (B) / we will have lost (C) / our lives (D).",
  ["Had you not", "reached in time", "we will have lost", "our lives"], "C",
  "'Had you not…' is the third conditional → **would** have lost.", "inverted 'Had you…' = 'If you had…'.")
P(GR, G, 13, "gs-en-conditionals", "Find the part with the error: Mausumi sings (A) / very sweet (B) / when she is (C) / in a good mood (D).",
  ["Mausumi sings", "very sweet", "when she is", "in a good mood"], "B",
  "*Sings* is a verb → needs an **adverb**: very **sweetly**.", "after linking verbs (looks, tastes) use an adjective.")
P(GR, G, 14, "gs-en-prepositions", "Find the part with the error: The government employees (A) / went doors to doors (B) / in a bid to (C) / collect some data (D).",
  ["The government employees", "went doors to doors", "in a bid to", "collect some data"], "B",
  "The fixed phrase is **door to door**.", "other fixed phrases: one of the + plural noun; too… to.")
P(GR, G, 15, "gs-en-conditionals", "Find the part with the error: If you have loan him a book (A) / he will lend it to someone else (B) / and you will (C) / never get it back (D).",
  ["If you have loan him a book", "he will lend it to someone else", "and you will", "never get it back"], "A",
  "*Loan* is mainly a noun; the verb is **lend** (If you lend him a book…).", "lend = give for a time; borrow = take.")
P(VO, G, 16, "gs-en-words", "Select the synonym of: Plagiarism",
  ["Theft of funds", "Theft of ideas", "Belief in Gods", "Arson"], "B",
  "Plagiarism = copying another's work or **ideas** as your own.", "arson = setting fire deliberately.")
P(VO, G, 17, "gs-en-words", "Select the synonym of: Licentious",
  ["Desire", "Heal", "Reluctant", "Immoral"], "D",
  "Licentious = lacking moral restraint → **immoral**.", "licence (freedom) taken too far.")
P(VO, G, 18, "gs-en-words", "Select the synonym of: Reprisal",
  ["Retaliation", "Reluctance", "Unequivocal", "Denial"], "A",
  "Reprisal = an act of **retaliation**.", "unequivocal = clear, without doubt.")
P(VO, G, 19, "gs-en-words", "Select the antonym of: Nepotism",
  ["Impartiality", "Favouritism", "Legitimate", "Clear"], "A",
  "Nepotism = favouring relatives; opposite = **impartiality**.", "favouritism is a synonym (trap).", trap="Favouritism means the same thing.")
P(VO, G, 20, "gs-en-words", "Select the antonym of: Illegible",
  ["Contempt", "Readable", "Illegal", "Clear"], "B",
  "Illegible = cannot be read → opposite **readable**.", "illegible ≠ illegal.")
P(VO, G, 21, "gs-en-idioms", "Meaning of the idiom: A square peg in a round hole",
  ["A person whose character makes him unsuitable for a job", "A man of importance", "A man who faces stiff competition", "A good bargain"], "A",
  "Something that does not fit → a person **unsuitable** for the job.", "the opposite: the right man in the right place.")
P(VO, G, 22, "gs-en-idioms", "Meaning of the idiom: To turn over a new leaf",
  ["To act in a foolish way", "To waste time in petty things", "To change one's behaviour in a positive way", "To do something funny"], "C",
  "Start afresh = **change one's behaviour for the better**.", "leaf = a page of a book.")
P(GR, G, 23, "gs-en-conditionals", "Fill in the blank: If she ___ a bird, she would fly.",
  ["were", "was", "had been", "is"], "A",
  "Unreal present condition → subjunctive **were** with every subject.", "I wish I **were**…")
P(VO, G, 24, "gs-en-idioms", "Fill in the blank: A group of fish is called ___.",
  ["collage", "school", "tour", "army"], "B",
  "A **school** (or shoal) of fish.", "a pride of lions, a pack of wolves.")
P(VO, G, 25, "gs-en-idioms", "Fill in the blank: A group of actors or performers is a ___.",
  ["troupe", "troop", "batch", "ballet"], "A",
  "Performers = a **troupe**; soldiers = a troop.", "troupe and troop sound alike — a common trap.", trap="Troop is for soldiers.")

# ---------------- AEGCL 2023 Q76-100 ----------------
for n, w, opts, ans, mean in [
    (76, "Penitent", ["Remorseful", "Obedient", "Innocent", "Respectful"], "A", "sorry for wrongdoing → **remorseful**"),
    (77, "Monticule", ["A small hut", "A small lake", "A small hill", "A narrow lane"], "C", "a **small hill** (mont = mountain)"),
    (78, "Primordial", ["Elementary", "Gloomy", "Feeling of happiness", "Important"], "A", "existing from the beginning, basic → **elementary**"),
    (79, "Veracity", ["Truth", "Various", "Perfection", "Judgement"], "A", "truthfulness → **truth** (ver = true)")]:
    P(VO, A, n, "gs-en-words", f"Choose the word nearest in meaning to: {w}", opts, ans, f"{w} = {mean}.", "break words into roots when unsure.")
for n, w, opts, ans, mean in [
    (80, "Burgeoning", ["Minimising", "Dwindling", "Increasing", "Disappearing"], "B", "growing fast; opposite **dwindling** (shrinking)"),
    (81, "Cessation", ["Commencement", "Renewal", "Continuing", "Interruption"], "A", "stopping; opposite **commencement** (start)"),
    (82, "Consanguinity", ["Estrangement", "Anarchy", "Similarity", "Prodigious"], "A", "blood relationship (sang = blood); opposite **estrangement**"),
    (83, "Rancid", ["Delicious", "Stale", "Fresh", "Rotten"], "C", "stale, rotten; opposite **fresh**")]:
    P(VO, A, n, "gs-en-words", f"Choose the word opposite in meaning to: {w}", opts, ans, f"{w}: {mean}.", "find the synonym first, then its opposite; cut options that are synonyms.")
for n, idm, opts, ans in [
    (84, "To read between the lines", ["To understand the hidden meaning", "To suspect", "To read carefully", "To find an alternate meaning"], "A"),
    (85, "Between the devil and the deep sea", ["To be tempted", "To be in a dilemma", "To be depressed", "To be indifferent"], "B"),
    (86, "To burn one's fingers", ["To suffer from meddling in something", "To get burnt on the hands", "To get injured in an accident", "To pay a small penalty"], "A"),
    (87, "Hobson's choice", ["Excellent choice", "No choice at all", "First choice", "The lost choice"], "B")]:
    P(VO, A, n, "gs-en-idioms", f"Choose the correct meaning of the idiom: {idm}", opts, ans, f"'{idm}' = {opts['ABCD'.index(ans)].lower()}.", "idioms never mean their literal words (trap: the literal option).")
for n, opts, ans in [
    (88, ["Dansuese", "Danseus", "Danseuse", "Densuace"], "C"),
    (89, ["Rihearsel", "Riharsel", "Rehearsel", "Rehearsal"], "D"),
    (90, ["Massacar", "Massacre", "Masacre", "Messacre"], "B"),
    (91, ["Sanctimonous", "Sanctimonious", "Sanctimoneous", "Sanctiminious"], "B")]:
    P(VO, A, n, "gs-en-idioms", "Choose the correct spelling.", opts, ans, f"Correct: **{opts['ABCD'.index(ans)]}**.", "say it in parts: re-hear-sal, mas-sa-cre, sanc-ti-mo-ni-ous, dan-seuse.")
P(VO, A, 92, "gs-en-idioms", "Which one of the following collective nouns is not appropriate?",
  ["A flock of wolves", "A pride of lions", "A parliament of owls", "A dray of squirrels"], "A",
  "Wolves come in a **pack**; flock is for sheep and birds.", "pride – lions; parliament – owls; dray – squirrels.")
P(GR, A, 93, "gs-en-prepositions", "Fill in the phrasal verb: The custody battle for the child ___ for many months.",
  ["dragged of", "dragged down", "dragged on", "dragged in"], "C",
  "**Drag on** = continue for too long.", "drag down = make worse or sadder.")
P(GR, A, 94, "gs-en-prepositions", "Fill in the phrasal verb: He started to ___ his life and then decided to embark on another journey.",
  ["look back on", "look back in", "look back from", "look back down"], "A",
  "**Look back on** = think about the past.", "look forward to = wait eagerly.")
P(GR, A, 96, "gs-en-prepositions", "Fill in the blank: His uncle is too proud to ask for ___.",
  ["hand outs", "hand ins", "hand overs", "hand downs"], "A",
  "**Handouts** = free gifts of money or food.", "hand-me-downs = used clothes passed on.")
P(GR, A, 97, "gs-en-prepositions", "Fill in the preposition: The watch is a gift ___ my father.",
  ["by", "of", "from", "in"], "C",
  "A gift **from** someone (to/for someone).", "presented to someone, by someone (passive).")
P(GR, A, 98, "gs-en-prepositions", "Fill in the preposition: They will leave the school ___ 9 PM.",
  ["since", "on", "for", "at"], "D",
  "Clock time → **at**.", "on Monday, in May.")
P(GR, A, 99, "gs-en-prepositions", "Fill in the preposition: They have quarrelled ___ a plot of land.",
  ["on", "at", "over", "for"], "C",
  "Quarrel **with** a person **over/about** a thing.", "angry with a person, at a thing.")
P(GR, A, 100, "gs-en-conditionals", "Add the question tag: Pranita sings very well, ___?",
  ["does she", "doesn't she", "isn't she", "aren't she"], "B",
  "Positive sentence, verb 'sings' (does) → **doesn't she**.", "negative sentence → positive tag.")
