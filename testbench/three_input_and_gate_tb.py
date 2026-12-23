from amaranth.sim import Simulator
from design.three_input_and_gate import AndGate

dut = AndGate()
async def bench(ctx):
    for a in range(2):
        for b in range(2):
            for c in range(2):
                ctx.set(dut.a,a)
                ctx.set(dut.b,b)
                ctx.set(dut.c,c)
                assert ctx.get(dut.y) == a&b&c
                await ctx.delay(1e-6)
sim = Simulator(dut)
sim.add_testbench(bench)
with sim.write_vcd("waveforms/three_input_and_gate.vcd"):
    sim.run()
    print("PASSED")