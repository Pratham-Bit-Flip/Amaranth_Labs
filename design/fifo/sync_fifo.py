from amaranth import*
class sync_fifo(Elaboratable):
    def __init__(self):
        self.clk = Signal()
        self.rst = Signal()
        self.buf_in = Signal(8)
        self.buf_out = Signal(8)
        self.wr_en = Signal()
        self.rd_en = Signal()
        self.buf_empty = Signal()
        self.buf_full = Signal()
        self.fifo_counter = Signal(8)
        self.buf_mem = Array(Signal(8, reset_less=True) for i in range(64))
        self.wr_ptr = Signal(7)
        self.rd_ptr = Signal(7)
        self.used = Signal(7)
        self.push = Signal()
        self.pop = Signal()

    def elaborate(self, platform):
        fifo = Module()
        fifo.domains.sync = ClockDomain("sync", async_reset=True)
        fifo.d.comb += [
            ClockSignal("sync").eq(self.clk),
            ResetSignal("sync").eq(self.rst),
            self.buf_empty.eq(self.wr_ptr == self.rd_ptr),
            self.buf_full.eq((self.wr_ptr[6] != self.rd_ptr[6]) & (self.wr_ptr[:6] == self.rd_ptr[:6])),
            self.used.eq(self.wr_ptr - self.rd_ptr),
            self.fifo_counter.eq(Cat(self.used, Const(0, 1))),
            self.push.eq(self.wr_en & ~self.buf_full & ~self.rst),
            self.pop.eq(self.rd_en & ~self.buf_empty & ~self.rst)
        ]
        with fifo.If(self.push):
            fifo.d.sync += self.buf_mem[self.wr_ptr[:6]].eq(self.buf_in)

        with fifo.If(self.rst):
            fifo.d.sync += [
                self.wr_ptr.eq(0),
                self.rd_ptr.eq(0),
                self.buf_out.eq(0)
                ]

        with fifo.Else():
            with fifo.If(self.push):
                fifo.d.sync += self.wr_ptr.eq(self.wr_ptr +1)
            with fifo.If(self.pop):
                fifo.d.sync += [
                    self.buf_out.eq(self.buf_mem[self.rd_ptr[:6]]),
                    self.rd_ptr.eq(self.rd_ptr+1)
                ]
        return fifo