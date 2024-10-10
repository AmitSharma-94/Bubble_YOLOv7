import torch
torch.__version__
print(torch.cuda.is_available())
print("you are here")
print(torch.cuda.device_count())
print("you are here")
print(torch.cuda.current_device())
print("you are here")
print(torch.cuda.device(0))
print("you are here")
print(torch.cuda.get_device_name(0))
