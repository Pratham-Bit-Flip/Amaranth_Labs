from amaranth.sim import Simulator
from design.and_gate import AndGate

dut = AndGate()
async def bench(ctx):

    ctx.set(dut.a,0)
    ctx.set(dut.b,0)
    assert ctx.get(dut.y) == 0
    await ctx.delay(1e-6)

    ctx.set(dut.a,0)
    ctx.set(dut.b,1)
    assert ctx.get(dut.y) == 0
    await ctx.delay(1e-6)

    ctx.set(dut.a,1)
    ctx.set(dut.b,0)
    assert ctx.get(dut.y) == 0
    await ctx.delay(1e-6)

    ctx.set(dut.a,1)
    ctx.set(dut.b,1)
    assert ctx.get(dut.y) == 1
    await ctx.delay(1e-6)

    print("And Gate: All tests passed!")

sim = Simulator(dut)
sim.add_testbench(bench)
with sim.write_vcd("and_gate.vcd"):
    sim.run()