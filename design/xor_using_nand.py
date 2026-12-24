from amaranth import *

class XORNAND(Elaboratable):
    def __init__(self):
        self.a = Signal()
        self.b = Signal()
        self.y = Signal()
        self.n1 = Signal()
        self.n2 = Signal()
        self.n3 = Signal()

    def elaborate(self, platform):
        gate = Module()
        gate.d.comb += [
            self.n1.eq(~(self.a & self.b)),
            self.n2.eq(~(self.a & self.n1)),
            self.n3.eq(~(self.b & self.n1)),
            self.y.eq(~(self.n2 & self.n3)),    
        ]
        return gate
        