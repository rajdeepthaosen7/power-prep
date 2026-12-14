**APDCL's 2023 GK part had 7 computer questions** (SIM, control unit, frame, sentinel, 1's complement, Murray code, data-flow method). As a software engineer you know most of this already; the job is to learn the **exam's exact words**, because the options are often all "true-sounding".

## Parts of a computer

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

```remember
**Speed order (fastest first):** registers > cache > RAM > SSD > hard disk. **Size order** is the reverse.
```

## Number systems and codes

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

## Networks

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

```remember
**"Packet" vs "frame":** at the data link layer the unit is called a **frame**; at the network layer, a **packet**; at the transport layer, a **segment**. APDCL 2023 asked "one packet on a data link is called" → **frame**.
```

## Words that look alike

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

## Abbreviations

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

```watchout
**RAM is volatile, ROM is not.** And a **byte** is 8 bits, not 4 (4 bits is a **nibble**). Easy marks lost to a hurried read.
```
