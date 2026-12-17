# Example: FPGA button toggles an LED (computer engineering)

- **Discipline:** computer engineering (digital logic)
- **Target model:** any capable LLM
- **Glossary sections used:** computer-engineering §1 Digital logic and circuit design, §2 VLSI, semiconductors and EDA, Using this glossary in prompts

## Rough request

> I just got an FPGA board and want a button to turn an LED on and off. Write a prompt for an AI to give me the code.

## Machine reasoning (not shown to the user)

- **Goal:** working first FPGA project and understanding why it works. **Deliverable:** HDL design, testbench, constraints, explanation. **Risk:** low.
- **Clarify or assume:** the board decides the clock frequency, pin names and constraints format. Made it a variable with an example rather than asking.
- **Elevation:** a beginner's naive design (LED toggles on `posedge button`) fails because of *switch bounce* and an *asynchronous input*. An engineer would add a *two-flip-flop synchronizer* against *metastability*, a counter-based *debouncer* sized from the clock frequency, *rising-edge detection*, a *toggle register*, a *synchronous reset*, a *parameterised* clock frequency, a self-checking *testbench* that simulates bounce, and the board's *constraints file*.

## Machine output

### How I read your request

You want an AI to write the complete code for your first FPGA project, a push button that toggles an LED, done the way an engineer would so it works reliably, plus an explanation you can learn from.

### The prompt

```
You are a digital design engineer who mentors students on their first FPGA projects. You write clean, synthesizable SystemVerilog and explain the reasoning behind each design choice.

Task: Write a design in which each press of a push button toggles an LED on the board below, with a testbench and constraints file, and explain how it works.

Board: <BOARD> (FPGA part: <FPGA_PART>, system clock: <CLOCK_FREQ_MHZ> MHz)
Toolchain: <TOOLCHAIN>
Button pin and polarity: <BUTTON_PIN_AND_POLARITY> (look up from the board's reference manual if I have not given it)
LED pin: <LED_PIN>

Design requirements:
1. Synchronize the button input to the system clock with a two-flip-flop synchronizer, and explain metastability in two or three sentences.
2. Debounce the synchronized input with a counter-based debouncer. Make the debounce time a parameter in milliseconds (default 10 ms) and compute the counter width from the clock frequency parameter.
3. Detect the rising edge of the debounced, active-high signal and toggle an LED register on each edge, so one press gives exactly one toggle.
4. Use a single clock domain, a synchronous reset, and non-blocking assignments in sequential logic. No latches, no gated clocks, no use of the button as a clock.
5. Parameterize CLK_FREQ_HZ and DEBOUNCE_MS at the top-level module.

Verification requirements:
6. Write a self-checking SystemVerilog testbench that simulates a bouncy button press (several rapid transitions before settling), a press shorter than the debounce time, and two clean presses, and asserts the LED toggles exactly the right number of times. Use a reduced DEBOUNCE_MS in simulation so it runs quickly, and say how.
7. Report how to run the simulation in <SIMULATOR> and what passing output looks like.

Implementation:
8. Provide the constraints file in the format <TOOLCHAIN> uses, with pin assignments, I/O standard, and a clock constraint for the system clock.
9. List the build steps from synthesis to programming the board.

Output format: sections for Overview (block diagram described in text), RTL code, Testbench, Constraints, Build and program steps, and How it works (plain-language explanation of each block for a beginner). Each file in its own code block with its file name.

If any board detail is uncertain, say so and tell me where in the board documentation to confirm it rather than guessing a pin. Before finishing, check that the code is synthesizable, the counter width is correct for the given clock and debounce time, and the testbench would fail if debouncing were removed.
```

### Fill these in

- `<BOARD>`, `<FPGA_PART>`, `<CLOCK_FREQ_MHZ>`: e.g. Digilent Basys 3, Artix-7 XC7A35T, 100 MHz
- `<TOOLCHAIN>`: e.g. AMD Vivado (XDC constraints), Quartus (QSF/SDC), Yosys + nextpnr (PCF/LPF)
- `<SIMULATOR>`: e.g. Vivado simulator, Verilator, Icarus Verilog
- `<BUTTON_PIN_AND_POLARITY>`, `<LED_PIN>`: from the board's reference manual or master constraints file

### Assumptions I made

- You want SystemVerilog rather than VHDL.
- You are new to FPGAs, so the explanation is aimed at a beginner.

### Why it is built this way

- Names the two real-world problems a naive design hits, **switch bounce** and **metastability**, and requires the standard fixes (debouncer, **two-flip-flop synchronizer**).
- Enforces **synthesizable-design rules** (single clock domain, no gated clocks, no latches) that prevent hard-to-debug hardware faults.
- Requires a **self-checking testbench** that would catch a missing debouncer, so the code is verified before it touches hardware.
- Asks for the **constraints file and build steps**, which beginners most often get stuck on.

### Tips for running it

Paste the relevant lines of your board's master constraints file so the AI uses the right pins. Follow-up prompt idea: extend the design to count presses on a seven-segment display.
