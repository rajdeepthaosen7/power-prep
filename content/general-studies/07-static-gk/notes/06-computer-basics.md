You use these things every day. So the danger is not that you don't know. It is that all four options **sound** right, and the examiner wants one exact word. This lesson gives each word a job in one place, a busy **restaurant kitchen**, so that you will never exchange two of them.

## Part 1: Inside the kitchen

An order comes in on paper. That is an **instruction**.

The **head chef** reads the order, understands it, and points: *you cut, you fry, now serve.* The head chef never cooks. That is the **Control Unit**: it **reads and interprets the instructions** and sends signals to the others.

The **cook** adds, subtracts, compares: is it hot enough? That is the **ALU**, the Arithmetic Logic Unit. Head chef and cook together are the **CPU**.

```example Who reads the order? (APDCL 2023)
Which part would interpret a program's instructions to initiate the control operation? (A) Logic unit (B) Control unit (C) Storage unit (D) Input
:::given four parts
:::find the one that reads and understands instructions
:::idea In the kitchen, who reads the order slip?
:::step The cook only works when told.
not the logic unit
:::step The store keeps things, and the door brings things in.
not these
:::step The head chef reads and gives the signs.
Control unit
:::answer **(B) Control unit**
:::remember *Interpret instructions* → control. *Add or compare* → ALU.
```

**Why so many kinds of memory?** Because fast memory is costly, and cheap memory is slow. So every kitchen has steps:

1. What is in the cook's **hand**: **registers**. Fastest, tiny.
2. The small bowl beside the stove: **cache**.
3. The **table**: **RAM**. Everything for tonight. At closing time the table is wiped clean. So RAM is **volatile**: no power, no data.
4. The **store room**: SSD, hard disk. Big, slow, keeps everything.

And the **recipe on the wall**, printed, never wiped: **ROM**. It tells how to open the kitchen in the morning (the start-up program). It is **non-volatile**. Software living in ROM is **firmware**: between soft and hard.

## Part 2: Why only 0 and 1?

A wire can easily say *current* or *no current*. Ten different levels would get mixed up in the noise. So a computer counts with two fingers: 0 and 1.

- One finger: a **bit**. Four bits: a **nibble**, a small bite. Eight bits: a **byte**.
- 2, 4, 8, 16 … $2^{10}$ = **1,024**. It is the nearest to a thousand, so 1 KB is 1,024 bytes.

**How to write "minus" when you have only 0 and 1?** First idea: turn every bit over. That is the **1's complement**. 10 becomes **01**, and 1011 becomes 0100 (APDCL 2023). *Its limit:* now zero can be written in two ways, 0000 and 1111. The repair: **add 1**. That is the **2's complement**, and all computers use it for negative numbers.

**How to write letters?** Give each letter a number.

- The telegraph printers had **5 bits**: the **Baudot or Murray code**. 5 bits give only 32 signs. *Limit: no small letters.*
- **ASCII**: **7 bits**, 128 signs. Enough for English. *Limit: what about অসমীয়া?*
- **Unicode**: room for every script of the world.

*You see, 5 → 7 → more. Each time the world grew.*

Two others: **BCD** writes each decimal digit in 4 bits, as in a digital clock. In the **Gray code** only **one bit changes** from a number to the next. It was made for turning wheels: if two bits had to change together, one would be late, and the reading would be wrong for a moment.

## Part 3: Sending a letter to another city

You write a long letter and want to send it by many hands.

- At home you cut it into pages: **segments** (transport).
- Each page goes into an envelope with the full address of the house: a **packet** (network layer). The address is the **IP address**: old style 32 bits, new style, **IPv6, 128 bits**, because the old addresses ran out.
- The postman puts envelopes in a **bag** for the next post office only. On the **link** between two neighbours it is a **frame** (data link layer).

So *"one packet on a data link is called"* → **frame** (APDCL 2023).

The full journey is described in **7 layers**, the **OSI model**: physical, data link, network, transport, session, presentation, application. *Please Do Not Throw Sausage Pizza Away.*

**Who works on the road?** A **switch** knows the people of one house and joins them. A **router** knows the way to other houses and joins **networks**. A **modem** changes the language: digital to wave and back (*mo*dulate, *dem*odulate). **DNS** is the phone book: you say the name, it gives the number. **SMTP** sends mail. **HTTPS** is HTTP inside a locked box.

House, city, country: **LAN, MAN, WAN**.

## Part 4: Words that confuse everybody

**Sentinel.** A sentinel is a guard who stands at the end of the line. In a program, a special value like −1 stands at the end of the data and says *stop, nobody after me*. APDCL asked it as *"the datum that would indicate the important state in an input or output"*. (A **flag** is different: it goes up when something has happened.)

**Data flow.** Before you change an office, you draw how papers move: from whom, to whom. That picture is a **data flow diagram**. It is used to **record and study a system**, one that exists or one you only imagine. A **flowchart** is smaller: the steps of **one program**.

**Compiler and interpreter.** You get a book in a language you don't know. One friend takes it home, translates the **whole book**, and returns it: **compiler**. Another sits next to you and translates **line by line**: **interpreter**. The first is quicker to read later. The second lets you begin now. An **assembler** translates only the machine's own short language.

**Bad guests (malware).** A **virus** can't walk; it needs a file to ride on. A **worm** crawls **by itself** through the network. A **trojan** comes as a gift, like the wooden horse of Troy. **Ransomware** locks your house and asks for money. **Phishing** throws a hook: *"Your account is blocked, press here."*

```example Virus or worm?
Malware that spreads from computer to computer by itself, without joining any file, is a (A) virus (B) worm (C) trojan (D) cookie
:::given four words
:::find the one that spreads alone
:::idea Think of the animal. Which one can crawl by itself?
:::step A virus in the body also needs a cell to live in.
virus needs a host
:::step A worm crawls.
worm
:::answer **(B) worm**
:::remember **V**irus needs a **v**ehicle.
```

## Part 5: The small card in your phone

What is a **SIM**? It is the **Subscriber Identity Module**. *Subscriber* = customer, *identity* = who you are. The phone is only a machine. The card tells the network that *this machine is now you*. It is a **smart card**, a small **integrated circuit**, and it holds the data that ties the phone to one network. APDCL asked all these as four statements, and all were correct.

The rest are easy if you read them as a sentence: **USB** Universal Serial Bus, **URL** Uniform Resource Locator, **HTML** HyperText Markup Language, **GPS** Global Positioning System, **PDF** Portable Document Format, **IoT** Internet of Things. **CAPTCHA** is the test that asks if you are a human.

**GPT** = **Generative Pre-trained Transformer.** *Generative*: it makes new text. *Pre-trained*: it has already read a lot before you came. *Transformer*: the kind of network inside, which looks at all words together. (It has nothing to do with the transformer of your paper.)

## Short summary for the exam

```remember
- **Control Unit** reads and interprets instructions. **ALU** calculates and compares.
- Speed: registers > cache > RAM > SSD > hard disk. **RAM volatile**, ROM not. Firmware lives in ROM.
- Nibble 4, **byte 8**, 1 KB **1,024**. 1's complement: flip (10 → **01**). 2's complement: flip **+ 1**.
- **Murray/Baudot 5 bits**, ASCII 7, Unicode all scripts. Gray: one bit changes.
- Data link: **frame**. Network: packet. Transport: segment. OSI: **7**. IPv4 32, **IPv6 128** bits.
- **Sentinel:** marks the end. **Data flow:** records and studies a system. Compiler whole, interpreter line by line.
- **Worm** spreads alone, virus needs a file.
- **SIM:** Subscriber Identity Module. **GPT:** Generative Pre-trained Transformer.
```

**Typical APSC question:** The 1's complement of 1011 is (A) 0100 (B) 0101 (C) 1100 (D) 1010. Answer: (A)

## The full lists, to look up later

You don't have to learn these. The story above has the ones that come most often. Come here when a question asks for one that is not in the story.

### Parts of a computer

| Part | What it does |
|---|---|
| **CPU** (Central Processing Unit) | the "brain"; has the **ALU**, the **Control Unit** and registers |
| **ALU** (Arithmetic Logic Unit) | does arithmetic (+, −) and logic (AND, OR, compare) |
| **Control Unit (CU)** | **reads and interprets the program's instructions** and sends control signals to the other parts |
| **Registers** | tiny, fastest memory inside the CPU |
| **Cache** | fast memory between CPU and RAM |
| **RAM** | main memory, **volatile** (lost when power goes) |
| **ROM** | **non-volatile**; holds the start-up program (BIOS/firmware) |
| Secondary storage | hard disk, SSD, pen drive: large, slow, non-volatile |

### Number systems and codes

| Item | Key fact |
|---|---|
| **Bit** | one binary digit (0 or 1) |
| **Nibble / Byte** | 4 bits / **8 bits** |
| 1 KB | **1,024 bytes** (2¹⁰) |
| **1's complement** | flip every bit: 1's complement of **10** is **01**; of 1011 is 0100 |
| **2's complement** | 1's complement **+ 1**; used for negative numbers |
| **ASCII** | **7-bit** code (128 characters); extended ASCII 8-bit |
| **Unicode** | covers all scripts, including Assamese and Bengali |
| **BCD** | each decimal digit in 4 bits |
| **Baudot / Murray code** | **5-bit** code used by **teleprinters** |
| **Gray code** | only **one bit changes** between neighbours |

### Networks

| Term | Meaning |
|---|---|
| **LAN / MAN / WAN** | network in a building / a city / across countries |
| **Frame** | one packet on a **data link** (layer 2) |
| **Packet** | unit at the **network** layer (layer 3) |
| **OSI model** | **7 layers**: physical, data link, network, transport, session, presentation, application |
| **IP address** | IPv4 is **32 bits**; IPv6 is **128 bits** |
| **Router / Switch** | joins networks (layer 3) / joins devices in one network (layer 2) |
| **Modem** | **mo**dulator–**dem**odulator: digital ↔ analog |
| **HTTP / HTTPS** | web pages / web pages with encryption |
| **SMTP** | sending email |
| **DNS** | turns names like *example.com* into IP addresses |
| **Bandwidth** | data per second, in bits per second (bps) |

### Words that look alike

| Term | Meaning |
|---|---|
| **Sentinel** | a special value that marks an important state, such as the **end of the data** (for example, −1 to stop input) |
| **Flag** | a bit that is set to show that some condition has happened |
| **Data flow diagram (DFD)** | a picture method to **record and analyse** how data moves through an existing or planned system |
| **Flowchart** | a picture of the steps of one program |
| **Compiler** | translates the **whole** program at once |
| **Interpreter** | translates and runs **one line at a time** |
| **Assembler** | assembly language → machine code |
| **Firmware** | software stored in ROM |
| **Malware** | harmful software: **virus** (needs a host file), **worm** (spreads by itself), **trojan** (looks useful), **ransomware** (locks files for money) |
| **Phishing** | fake messages that trick you into giving passwords |

### Abbreviations

| Short form | Full form |
|---|---|
| **SIM** | **Subscriber Identity Module** |
| **GPS** | Global Positioning System |
| **USB** | Universal Serial Bus |
| **URL** | Uniform Resource Locator |
| **HTML** | HyperText Markup Language |
| **PDF** | Portable Document Format |
| **OTP** | One-Time Password |
| **Wi-Fi** | wireless LAN (IEEE **802.11**) |
| **AI / ML** | Artificial Intelligence / Machine Learning |
| **GPT** | Generative Pre-trained Transformer |
| **IoT** | Internet of Things |
| **CAPTCHA** | Completely Automated Public Turing test to tell Computers and Humans Apart |
