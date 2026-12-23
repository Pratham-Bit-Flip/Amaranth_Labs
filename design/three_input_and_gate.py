from amaranth import *
class AndGate(Elaboratable):
    def __init__(self):
      self.a = Signal()
      self.b = Signal()
      self.c = Signal()
      self.y = Signal()

    def elaborate(self,platform):
        gate = Module()
        gate.d.comb += self.y.eq(self.a & self.b & self.c)
        return gate

