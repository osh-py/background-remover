from rembg import remove
import subprocess as cmd

print(r'''
 _____                                                                                                    _____ 
( ___ )--------------------------------------------------------------------------------------------------( ___ )
 |   |                                                                                                    |   | 
 |   |  ____             _                                   _   ____                                     |   | 
 |   | | __ )  __ _  ___| | ____ _ _ __ ___  _   _ _ __   __| | |  _ \ ___ _ __ ___   _____   _____ _ __  |   | 
 |   | |  _ \ / _` |/ __| |/ / _` | '__/ _ \| | | | '_ \ / _` | | |_) / _ \ '_ ` _ \ / _ \ \ / / _ \ '__| |   | 
 |   | | |_) | (_| | (__|   < (_| | | | (_) | |_| | | | | (_| | |  _ <  __/ | | | | | (_) \ V /  __/ |    |   | 
 |   | |____/ \__,_|\___|_|\_\__, |_|  \___/ \__,_|_| |_|\__,_| |_| \_\___|_| |_| |_|\___/ \_/ \___|_|    |   | 
 |   |                       |___/                                                                        |   | 
 |___|                                                                                                    |___| 
(_____)--------------------------------------------------------------------------------------------------(_____)             

''')

giris = input("Enter image's path: ")
cikis = input("Enter output path: ")

input_path = giris.replace("\\", "/").strip('"')
if cikis=="":
    output_path = "C:/"
else:
    output_path = cikis.replace("\\","/")
    
file_name = input("Enter file name: ")
if file_name=="":
    file_name="removed image.png"
with open(input_path, mode='rb') as i:
    with open(f"{output_path}/{file_name}.png", mode='wb') as o:
        input_file = i.read()
        output_file = remove(input_file)
        o.write(output_file)

print(r'''
 ____  _   _  ____ ____ _____ ____  
/ ___|| | | |/ ___/ ___| ____/ ___| 
\___ \| | | | |  | |   |  _| \___ \ 
 ___) | |_| | |__| |___| |___ ___) |
|____/ \___/ \____\____|_____|____/ 

''')
cmd.call("pause", shell=True)