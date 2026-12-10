<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

This design is a 4 bit synchronous up counter with an enable and an active low reset. All four flip flops use the same clock. On every rising edge of `clk`:

- if `rst_n` is 0, the count is cleared to 0000
- else if `enable` (ui[0]) is 1, the count goes up by one, and after 15 (1111) it wraps to 0
- else the count holds its value

The count is driven on uo[3:0].

## How to test

Hold `rst_n` low for a few clocks, then release it. With ui[0] = 0 the count stays at 0. Set ui[0] = 1 and the count on uo[3:0] steps 1, 2, 3, ... 15, 0 once per clock. Set ui[0] = 0 again and the count holds. The cocotb test in `test/test.py` checks all of these steps.

## External hardware

None. One switch on ui[0] and four LEDs on uo[3:0] are enough; use a slow clock to watch the LEDs count.
