import torch
path = r'c:\Digital Design SEM II\python\LLM\gpt2-medium355M-sft.pth'
print('loading checkpoint...')
ckpt = torch.load(path, map_location='cpu')
print('type:', type(ckpt))
if isinstance(ckpt, dict):
    print('top keys:', list(ckpt.keys())[:20])
    if 'model_state_dict' in ckpt:
        print('model_state_dict sample keys:', list(ckpt['model_state_dict'].keys())[:20])
    elif 'state_dict' in ckpt:
        print('state_dict sample keys:', list(ckpt['state_dict'].keys())[:20])
    else:
        print('dict sample keys:', list(ckpt.keys())[:50])
else:
    try:
        print('checkpoint keys:', list(ckpt.keys())[:50])
    except Exception as e:
        print('cannot iterate checkpoint:', e)
