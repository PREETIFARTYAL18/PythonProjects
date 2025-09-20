import my_torch_test

# Replace "your_checkpoint_file.pth" with the actual file path
checkpoint = torch.load("C:\Users\ppree\Downloads\ComfyUI_windows_portable_nvidia\ComfyUI_windows_portable\ComfyUI\models\checkpoints.pth", weights_only=False)
print("Checkpoint loaded successfully!")
