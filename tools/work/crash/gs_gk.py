from gs_lib import Q
AS = ("general-studies", "06-assam-gk")
ST = ("general-studies", "07-static-gk")
G = "APGCLGS-2023"
A = "AEGCLGS-2023"

def P(where, code, n, topic, stem, opts, ans, why, also=None):
    sol = f"**Idea:** {why}" + (f"\n\n**Also remember:** {also}" if also else "")
    return Q(where, f"{code.lower().replace('gs-2023','-gs-2023')}-{n}", topic, [(code, n, 1)], stem, opts, ans, sol)

# ---------------- Assam ----------------
P(AS, A, 56, "gs-as-history", "In which year was Assam separated from Bengal and made a Chief Commissioner's province?",
  ["1905", "1947", "1874", "1857"], "C", "In **1874** Assam became a Chief Commissioner's province with Shillong as capital.",
  "1905: it joined 'Eastern Bengal and Assam' (Partition of Bengal).")
P(AS, A, 58, "gs-as-history", "Who among the following from Assam participated in the Round Table Conference in London in 1930?",
  ["Tarun Ram Phukan", "Gopinath Bordoloi", "Chandradhar Barua", "Bijoy Bhagawati"], "C",
  "**Chandradhar Barua**, Jonaki-era poet, represented Assam ('Other Provinces') at the First Round Table Conference.", None)
P(AS, A, 63, "gs-as-history", "Which Ahom king built the famous Dhodar Ali road from Kamargaon, Golaghat to Joypur, Dibrugarh?",
  ["Rudra Singha", "Gadadhar Singha", "Pratap Singha", "Gaurinath Singha"], "B",
  "**Gadadhar Singha** (1681–96) built the Dhodar Ali with labour of the poor ('dhodar' = idle).", "Rudra Singha built the Jaysagar tank.")
P(AS, A, 65, "gs-as-geography", "Match the national parks / wildlife sanctuaries with their locations: a. Nameri NP, b. Raimona NP, c. Laokhowa WLS, d. Gibbon WLS, e. Pabitora WLS, f. Pani-Dihing WLS — 1. Jorhat, 2. Nagaon, 3. Morigaon, 4. Kokrajhar, 5. Sibsagar, 6. Sonitpur",
  ["a-5, b-4, c-1, d-6, e-3, f-2", "a-6, b-4, c-2, d-1, e-3, f-5", "a-2, b-1, c-6, d-4, e-3, f-5", "a-6, b-3, c-1, d-2, e-3, f-5"], "B",
  "Nameri–Sonitpur, Raimona–Kokrajhar, Laokhowa–Nagaon, Gibbon–Jorhat, Pabitora–Morigaon, Pani-Dihing–Sibsagar.", "Pobitora has the densest rhino population.")
P(AS, A, 66, "gs-as-culture", "Match the writers with their novels: a. Homen Borgohain, b. Syed Abdul Malik, c. Debendranath Acharya, d. Chandra Prasad Saikia, e. Birendra Kumar Bhattacharya, f. Nirupama Borgohain — 1. Abhijatri, 2. Mrityunjay, 3. Maharathi, 4. Aghari Atmar Kahini, 5. Jangam, 6. Pita Putra",
  ["5 4 2 1 3 6", "5 6 1 2 3 4", "6 1 2 3 5 4", "6 4 5 3 2 1"], "D",
  "Pita Putra – Homen; Aghari Atmar Kahini – Malik; Jangam – Acharya; Maharathi – Saikia; Mrityunjay – Birendra; Abhijatri – Nirupama → **6 4 5 3 2 1**.", "Mrityunjay won the Jnanpith (1979).")
P(AS, A, 73, "gs-as-culture", "Kirtan Ghosha composed by Srimanta Sankardev is a collection of spiritual verses meant for community singing. Who was the first person to retrieve and print the Kirtan Ghosha from the original written on the bark of the Sanchi tree?",
  ["Ananda Chandra Agarwala", "Jyoti Prasad Agarwala", "Haribilash Agarwala", "Chandra Kumar Agarwala"], "C",
  "**Haribilash Agarwala** first printed the Kirtan Ghosha from the sanchipat manuscript.", "Jyoti Prasad Agarwala made the first Assamese film, Joymati (1935).")
P(AS, A, 74, "gs-as-culture", "Match the poets with their sobriquets: a. Kamalakanta Bhattacharya, b. Parvati Prasad Baruah, c. Ratnakanta Borkakoti, d. Raghunath Choudhary, e. Rudra Baruah, f. Binanda Chandra Baruah — 1. Sewali Kavi, 2. Bihogi Kavi, 3. Luit Konwar, 4. Geeti Kavi, 5. Dhwani Kavi, 6. Agni Kavi",
  ["6 4 1 2 3 5", "5 3 1 2 4 6", "4 5 6 3 1 2", "3 2 5 1 6 4"], "A",
  "Agni Kavi – Kamalakanta; Geeti Kavi – Parvati Prasad; Sewali Kavi – Ratnakanta; Bihogi Kavi – Raghunath; Luit Konwar – Rudra Baruah; Dhwani Kavi – Binanda → **6 4 1 2 3 5**.", None)
P(AS, A, 72, "gs-as-culture", "Who is the director of the movie 'Anunaad — The Resonance', awarded the best film on social issues at the 69th National Film Awards (for 2021)?",
  ["Biswajeet Bora", "Rima Das", "Reema Borah", "Reema Kagti"], "C", "**Reema Borah** directed *Anunaad*.", "Rima Das made *Village Rockstars*.")
P(AS, G, 87, "gs-as-culture", "Match the books to their authors: a. Aatmanusandhan, b. Asimat Jar Heral Seema, c. Iyaruingam, d. Dhanya Nara Tanu Bhal — 1. Birendra Kumar Bhattacharya, 2. Homen Borgohain, 3. Syed Abdul Malik, 4. Kanchan Baruah",
  ["1 2 3 4", "2 4 1 3", "3 4 1 2", "4 1 2 3"], "B",
  "Aatmanusandhan – Homen Borgohain; Asimat Jar Heral Seema – Kanchan Baruah; Iyaruingam – Birendra Kumar Bhattacharya; Dhanya Nara Tanu Bhal – Syed Abdul Malik → **2 4 1 3**.", None)
P(AS, G, 89, "gs-as-culture", "Which of the following Assamese writers have been awarded the Jnanpith Award? (i) Nilmani Phukan (ii) Mamoni Raisom Goswami (iii) Homen Borgohain (iv) Birendra Kumar Bhattacharya",
  ["(i), (ii) and (iii)", "(i), (ii) and (iv)", "(i), (iii) and (iv)", "(ii), (iii) and (iv)"], "B",
  "Jnanpith from Assam: Birendra Kumar Bhattacharya (1979), Mamoni Raisom Goswami (2000), Nilmani Phukan (2021).", "Homen Borgohain won the Sahitya Akademi, not the Jnanpith.")

# ---------------- static GK ----------------
P(ST, A, 51, "gs-st-science", "Which of the following parts of the Sun is visible to humans?",
  ["Photosphere", "Corona", "Chromosphere", "Core"], "A", "The bright surface we see is the **photosphere**.", "corona: seen in a total eclipse.")
P(ST, A, 52, "gs-st-science", "Which is the first city in India to have 100 percent drink-from-tap water supply?",
  ["Puri", "Guwahati", "Gangtok", "Pune"], "A", "**Puri** (Odisha, 2021, 'Drink from Tap' mission).", None)
P(ST, A, 54, "gs-st-science", "In which country does the Indian Government organise an annual flagship cultural festival called SARANG?",
  ["South Korea", "Vietnam", "Cambodia", "Malaysia"], "A", "**SARANG** (Korean for 'love') is held in **South Korea**.", None)
P(ST, A, 55, "gs-st-science", "Name the rescue operation launched by the Indian Government to evacuate its stranded citizens from conflict-ridden Sudan.",
  ["Operation Ganga", "Operation Kaveri", "Operation Narmada", "Operation Krishna"], "B", "**Operation Kaveri** (April 2023).", "Ganga = Ukraine (2022); Ajay = Israel (2023).")
P(ST, A, 57, "gs-st-science", "Match the countries with their capitals: a. Azerbaijan, b. Uzbekistan, c. Turkmenistan, d. Kazakhstan — 1. Ashgabat, 2. Astana, 3. Baku, 4. Tashkent",
  ["4 1 2 3", "2 3 4 1", "1 4 2 3", "3 4 1 2"], "D", "Baku, Tashkent, Ashgabat, Astana → **3 4 1 2**.", None)
P(ST, A, 60, "gs-st-days-awards", "The Sustainable Development Goals (SDGs) came into existence when the 193 member nations of the UN adopted a series of goals to be achieved by 2030. How many goals and targets were earmarked?",
  ["7 goals, 169 targets", "17 goals, 169 targets", "25 goals, 150 targets", "15 goals, 175 targets"], "B", "**17 goals, 169 targets** (2015).", None)
P(ST, A, 61, "gs-st-days-awards", "Match the folk theatres with their states: a. Tamasha, b. Therukoothu, c. Theyyam, d. Jatra, e. Bhaona, f. Dashavatar — 1. Tamil Nadu, 2. Maharashtra, 3. West Bengal, 4. Kerala, 5. Goa and Konkan region, 6. Assam",
  ["2 1 4 3 6 5", "5 4 1 6 3 2", "2 1 4 5 3 6", "5 4 1 6 2 3"], "A",
  "Tamasha–Maharashtra, Therukoothu–Tamil Nadu, Theyyam–Kerala, Jatra–West Bengal, Bhaona–Assam, Dashavatar–Goa/Konkan.", None)
P(ST, A, 64, "gs-st-days-awards", "Who amongst the following did not win the Nobel Prize for literature?",
  ["Leo Tolstoy", "Winston Churchill", "Ernest Hemingway", "None of these"], "A", "**Tolstoy** was nominated but never won.", "Churchill 1953, Hemingway 1954.")
P(ST, A, 67, "gs-st-days-awards", "The Indian Constitution was adopted on 26th November, 1949 and came into force on 26th January, 1950. How many articles and schedules constituted the original Constitution?",
  ["375 articles, 7 schedules", "395 articles, 8 schedules", "395 articles, 12 schedules", "390 articles, 12 schedules"], "B", "Original: **395 articles, 8 schedules** (22 parts).", "now 12 schedules.")
P(ST, A, 70, "gs-st-science", "Which famous theoretical physicist, known as the father of the atomic bomb, sought solace in the philosophy of the Bhagavad Gita after Hiroshima and Nagasaki?",
  ["Albert Einstein", "J. Robert Oppenheimer", "Ernest Rutherford", "Enrico Fermi"], "B", "**J. Robert Oppenheimer** led the Manhattan Project.", None)
P(ST, A, 71, "gs-st-science", "On 18th July, 2023, Prime Minister Narendra Modi inaugurated the new terminal of the Veer Savarkar International Airport. Where is it located?",
  ["Nasik", "Rajkot", "Port Blair", "Pune"], "C", "Veer Savarkar International Airport is at **Port Blair** (Sri Vijaya Puram).", "Port Blair was renamed Sri Vijaya Puram in 2024.")
P(ST, A, 75, "gs-st-science", "Which of the following is an mRNA vaccine used against COVID-19 infection?",
  ["Sinovac", "Moderna", "Sputnik", "Novavax"], "B", "**Moderna** (and Pfizer-BioNTech) are mRNA vaccines.", "Sinovac: inactivated virus; Sputnik: viral vector; Novavax: protein.")
P(ST, G, 88, "gs-st-days-awards", "Consider the statements: (i) The Bible is the best-selling book of all time. (ii) The Lord of the Rings is the best-selling book series of all time.",
  ["Both (i) and (ii) are true", "(i) is true and (ii) is false", "(i) is false and (ii) is true", "Both (i) and (ii) are false"], "B", "The Bible is the best-selling book; the best-selling **series** is **Harry Potter**.", None)
P(ST, G, 90, "gs-st-days-awards", "Which of the following movies was India's official entry to the Academy Awards, 2023?",
  ["RRR", "The Elephant Whisperers", "Chhello Show", "Sardar Udham"], "C",
  "**Chhello Show** (Gujarati) was India's official entry; RRR's 'Naatu Naatu' and *The Elephant Whisperers* won Oscars in other categories.", None)
P(ST, G, 91, "gs-st-days-awards", "Match the international recognitions with their fields: a. Ramon Magsaysay Award, b. The Fields Medal, c. The Pulitzer Prize, d. The Hugo Award — 1. Mathematics, 2. Novel and short stories, 3. Governance, leadership, public service, 4. Journalism",
  ["3 1 4 2", "2 1 4 3", "1 3 2 4", "4 1 3 2"], "A", "Magsaysay – public service; Fields – maths; Pulitzer – journalism; Hugo – (science-fiction) novels and stories → **3 1 4 2**.", None)
P(ST, G, 92, "gs-st-days-awards", "What does GPT stand for in ChatGPT?",
  ["General Purpose Trainee", "Generated Transformer Programmable", "Generate Program Train", "Generative Pre-trained Transformer"], "D", "**Generative Pre-trained Transformer**.", None)
P(ST, G, 93, "gs-st-science", "Lithium reserves were newly discovered in which of the following places in India? (i) Reasi, Jammu and Kashmir (ii) Chatrapur, Odisha (iii) Domiasiat, Meghalaya (iv) Degana, Rajasthan",
  ["(i) and (ii)", "(i) and (iv)", "(ii) and (iii)", "(ii) and (iv)"], "B", "**Reasi (J&K)** and **Degana (Rajasthan)**, 2023.", "Domiasiat is known for uranium.")
P(ST, G, 95, "gs-st-science", "Which of the following statements about ISRO is false? (i) S. Somanath was the Chairman of ISRO (2023). (ii) Chandrayaan-3 was planned for launch between 12 and 19 July 2023. (iii) The launch took place from Sriharikota. (iv) Chandrayaan-3 is a joint collaboration between ISRO and Roscosmos.",
  ["(i)", "(ii)", "(iii)", "(iv)"], "D", "Chandrayaan-3 was **ISRO's own** mission — not with Roscosmos.", "V. Narayanan became ISRO chairman in January 2025.")
P(ST, G, 96, "gs-st-days-awards", "Match the days to their dates: a. International Women's Day, b. International Yoga Day, c. World Environment Day, d. International Labour Day — 1. May 1, 2. June 5, 3. June 21, 4. March 8",
  ["3 2 4 1", "4 3 2 1", "2 3 1 4", "1 2 3 4"], "B", "Women's Day 8 Mar, Yoga Day 21 Jun, Environment Day 5 Jun, Labour Day 1 May → **4 3 2 1**.", None)
P(ST, G, 97, "gs-st-days-awards", "Which of the following statements are true? (i) Children's Day in India is celebrated on November 14. (ii) World Children's Day takes place on November 20. (iii) November 14 marks the birthday of Pandit Jawaharlal Nehru. (iv) November 20 marks the adoption of the Declaration of the Rights of the Child by the UN in 1959.",
  ["(i) and (ii) only", "(i), (ii) and (iii) only", "(i), (iii) and (iv) only", "(i), (ii), (iii) and (iv)"], "D", "All four are true.", "the UN Convention on the Rights of the Child was also adopted on 20 Nov (1989).")
P(ST, G, 98, "gs-st-days-awards", "Which of the following statements is false regarding Vijay Diwas?",
  ["It takes place on 17 December.", "It marks the day of surrender by Pakistani troops in the 1971 war.", "It is celebrated in India and Bangladesh.", "It honours the soldiers of the 1971 war."], "A", "Vijay Diwas is on **16 December**. (Options B–D are reworded: the scan is unreadable there.)", "Kargil Vijay Diwas: 26 July.")
