from amaranth.sim import Simulator
from design.All_Gate import AllGate

dut = AllGate()
async def bench(ctx):
    for a in range(2):
        for b in range(2):
            ctx.set(dut.a,a)
            ctx.set(dut.b,b)
            assert ctx.get(dut.and_y)==(a&b)
            assert ctx.get(dut.or_y)==(a|b)
            assert ctx.get(dut.xor_y)==(a^b)
            assert ctx.get(dut.not_y)==(a^1)
            assert ctx.get(dut.nand_y)==((a&b)^1)
            assert ctx.get(dut.nor_y)==((a|b)^1)
            assert ctx.get(dut.xnor_y) == ((a^b)^1)
            await ctx.delay(1e-6)
sim = Simulator(dut)
sim.add_testbench(bench)
with sim.write_vcd("waveforms/allgate.vcd"):
    sim.run()
print("PASS")