import triton
import triton.language as tl

@triton.jit
def mat_add(
  rows: list[list[torch.dtype]],
  cols: list[list[torch.dtype]]
):
  pass
