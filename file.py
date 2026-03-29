# Creating the file and writing data into it
try: 
    with open('newFile.pdf', 'r') as file:
        data = file.read()
        print(data)
except FileNotFoundError:
    print("The file does not exist.")
