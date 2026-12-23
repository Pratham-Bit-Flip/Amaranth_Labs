from amaranth import *

class AllGate(Elaboratable):
    def __init__(self):
        self.a = Signal()
        self.b = Signal()
        self.and_y = Signal()
        self.or_y = Signal()
        self.xor_y = Signal()
        self.not_y = Signal()
        self.nand_y = Signal()
        self.nor_y = Signal()
        self.xnor_y = Signal()

    def elaborate(self,platform):
        gate = Module()
        a, b = self.a , self.b
        gate.d.comb +=[
            self.and_y.eq(a&b),
            self.or_y.eq(a|b),
            self.xor_y.eq(a^b),
            self.not_y.eq(~a),
            self.nand_y.eq(~(a&b)),
            self.nor_y.eq(~(a|b)),
            self.xnor_y.eq(~(a^b)),
        ]
        return gate
        