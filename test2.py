import os
import subprocess

user_input = "__import__('os').system('echo Injected!')"  
eval(user_input)

code = "print('Running dangerous exec...')"  
exec(code)

os.system("del important_file.txt")   

subprocess.Popen("echo Hacked!", shell=True)
