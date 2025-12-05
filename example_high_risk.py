import os

password = "123456"
api_key = "sk-TEST-KEY-123"

def dangerous():
    os.system("rm -rf /")  # dangerous command

eval("print('Hacked!')")

print("Done")
