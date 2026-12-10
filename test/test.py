# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0
# ECE 5960 A22: cocotb test of the 4 bit up counter with enable and reset

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge


async def count(dut):
    await FallingEdge(dut.clk)  # sample away from the rising edge
    return int(dut.uo_out.value) & 0xF


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset (rst_n low), enable = ui_in[0] = 0
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    assert await count(dut) == 0, "counter must be 0 during reset"
    dut.rst_n.value = 1

    dut._log.info("Test project behavior")

    # Enable low: the counter must hold at 0
    await ClockCycles(dut.clk, 10)
    assert await count(dut) == 0, "counter must hold while enable = 0"

    # Enable high: count up one step per clock, through 15 and back to 0
    dut.ui_in.value = 1
    expected = 0
    for _ in range(20):
        await ClockCycles(dut.clk, 1)
        expected = (expected + 1) % 16
        got = await count(dut)
        dut._log.info(f"enable=1 counter_out={got:2d} ({got:04b})")
        assert got == expected, f"expected {expected}, got {got}"

    # Enable low again: the counter must hold its value
    dut.ui_in.value = 0
    held = await count(dut)
    await ClockCycles(dut.clk, 8)
    assert await count(dut) == held, "counter must hold while enable = 0"

    # Reset in the middle of counting
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 2)
    assert await count(dut) == 0, "reset must clear the counter"
    dut.rst_n.value = 1

    # Unused outputs stay 0
    assert int(dut.uo_out.value) >> 4 == 0
    dut._log.info("Counter test passed")
