import triton, torch
import triton.language as tl

dtypes: list[torch.dtype] = [torch.float16, torch.float32, torch.float64]

torch_randints_init: list[torch.tensor] = []
triton_randints_tensors_init = []

for dtype in dtypes:
  torch_randints_init.append(torch.randint(0, 2, (3, 3), dtype=dtype))

if __name__ == "__main__":
  
