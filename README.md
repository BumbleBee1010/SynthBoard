# SynthBoard
Synth board is a cross between a synthesiser and a soundboard. There is two rotary encoders, for volume and frequency, and 9 Mx switches the bottom 3 will control play/pause and scrubbing backwards and forward. The other 6 button will play custom prerecorded sounds upon pressing them, like a soundboard.
## Goals
My goal for the project is to help make or edit music. The rotary encoders will probably control volume and frequency. The MX switches will pause and play the audio and skip it forward and backward. I still need to decide exactly what the other MX switches will do but they will have a function. I took inspiration from other macro pads on the internet.

## PCB design 
At first I laid the switches in a 3 by 3 grid on the left, and the rotary encoders in the bottom right with the RP and ARGB ring above in the top right. The whole PCB was 110mm by 70mm. But it cost more than I thought. I looked at it and it was because the board was over 100mm by 100mm. Because of this, I narrowed my PCB to fit within the dimensions and I also added and moved some of the screw holes. I tried ordering it again and it was less, and it was at the cheaper price I expected. I also did a copper GND pour on both sides. The rp will be on pin headers so the usb-c port should be accessible.

<img width="948" height="662" alt="image" src="https://github.com/user-attachments/assets/dbe1d0a8-ac2a-4f59-8110-80688061fe7e" />

*image of the PCB layout
<img width="1007" height="639" alt="image" src="https://github.com/user-attachments/assets/4c22c78a-27a2-4470-8c01-9f72abbab269" />

*model image of PCB (only had rp2040 zero model btw)
## Schematic
The schematic was designed in EasyEDA and the parts found in the library. I used net ports to make it look neat and tidy, with each components having space around them.

<img width="1059" height="592" alt="Schematic Diagram" src="https://github.com/user-attachments/assets/f548031c-8f0f-48a6-b729-29c1f2bab4cb" />

*image of schematic diagram 
## BOM
I found parts cheaply in AliExpress and the PCB on JLCPCB. Unfortunately it is slightly over $30. The BOM is estimated pricing as of December 2026.


| Item | Qty | Supplier | Cost/item | Total Cost | Link |
| :--- | :---: | :--- | :---: | :---: | :--- |
| Gateron Milky Yellow Pro Switches 5 Pin(21pcs) | 2 | AliExpress | $4.87 | $4.87 | [Link](https://www.aliexpress.com/item/4001008223393.html) |
| 20Pcs PBT Blank Keycaps | 1 | AliExpress | $5.56 | $5.56 | [Link](https://www.aliexpress.com/item/1005007683242914.html) |
| RP2040-Zero Microcontroller | 1 | AliExpress | $3.22 | $3.22 | [Link](https://www.aliexpress.com/item/1005008738491752.html) |
| 5PCS 20 Position Rotary Encoder EC11 blue with 15mm plum handle | 1 | AliExpress | $3.04 | $3.04 | [Link](https://www.aliexpress.com/item/1005007643925677.html) |
| Synth macro pad PCB (x5) | 1 | Jlc3dp | $4.00 | $4.00 | [Link](https://jlc3dp.com/shopcart/cart?source=3D) |
| Estimated total shipping | 1 | — | — | $6.55 | — |
| **Project Total** | | | | **$32.11** | |

## Code
I have done some basic code but it will be updated in future (couple weeks/months hopefully). Please note, I see no need to add an image along side the code.
