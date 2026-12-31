**Answer: (C) Frame.**

### The idea
You send a letter from Guwahati to Delhi. First the **letter** itself, then you put it in an envelope with the address, the post puts it in a sack for the next city, the sack goes on a truck. At each stage something is wrapped round it, and it gets a new name.

| Layer | Name of the parcel | Address on it |
|---|---|---|
| 4 transport | **segment** | port |
| 3 network | **packet** | IP |
| 2 data link | **frame** | MAC |
| 1 physical | **bits** | none |

### This question, step by step
1. Data link layer → **frame**. Option **(C)**.

### Why not the others
- **(D) Packet** is the main trap: in daily talk everything is a "packet". It belongs to the network layer.
- **(A) Segment**: transport layer.
- **(B) Bit**: physical.

### Why "frame"?
It really is a **frame** round the packet: a header in front, a trailer (checksum, CRC) behind. Only this layer adds something at the **end** too.

### Remember downwards
**S**egment, **P**acket, **F**rame, **B**its: "**S**ome **P**eople **F**ear **B**irthdays".

### Which device works where?
- **Hub, repeater**: layer 1
- **Switch, bridge**: layer 2 (looks at the MAC address)
- **Router**: layer 3 (looks at the IP address)

The layers 5 to 7 simply say *data*.

```remember
**S**ome **P**eople **F**ear **B**irthdays: 4 segment, 3 packet, **2 frame**, 1 bit.
```
