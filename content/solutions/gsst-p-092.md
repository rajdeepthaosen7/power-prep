**Answer: (C) Turns website names into IP addresses.**

### The idea, as a story
You want to call Ravi. You know his **name**, but the phone needs a **number**. So you look in the contacts. On the internet it's the same: people remember *google.com*, machines need 142.250.x.x. The contact list of the whole internet is **DNS**: *Domain Name System* (Paul Mockapetris, 1983).

### This question
Name → IP address → **(C)**.

### Why not the others
- **(B) Assigns MAC addresses**: they're given by the maker of the card. The main trap is a cousin: **DHCP** gives out **IP** addresses to the devices of a network.
- **(D) Sends email**: SMTP.
- **(A) Encrypts**: HTTPS (TLS).

### What happens when you type an address?
1. Your computer asks the DNS server: "What number has this name?"
2. Answer: the IP address (kept for a while in the cache).
3. The browser opens a connection to it (TCP), then asks for the page (HTTP).

If the DNS is down, "the internet is dead", though all cables work.

### Protocols in one list
| | Does | Port |
|---|---|---|
| HTTP / HTTPS | web pages | 80 / 443 |
| SMTP | **send** mail | 25 |
| POP3, IMAP | **fetch** mail | 110, 143 |
| FTP | files | 21 |
| **DNS** | **names** | **53** |

### Endings
.in India, .gov government, .edu education, .org organisation.

```remember
**DNS** = contact list of the internet: name → number.
```
