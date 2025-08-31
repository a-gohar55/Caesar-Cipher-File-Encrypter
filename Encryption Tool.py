#encryption tool
print("1. Encrypt a message\n", end= '')
print("2. Decrypt a message\n", end ='')
print("3. Encrypt a file\n", end = '')
print("4. Decrypt a file\n", end = '')
print("5. Quit\n")

input_dex = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

output_dex= ['b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n',
 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a']

caps = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def encrypt_message():
    for i in message1:
        if i not in input_dex and not i.isdigit() and not i.isalpha():
            print(i, end = '')
        elif i in input_dex and i.islower():
            index1 = input_dex.index(i)
            a = index1
            output1 = output_dex[a]
            print(output1, end = '')
        elif i in caps:
            x = i.lower()
            index2 = input_dex.index(x)
            b = index2
            output2 = output_dex[b]
            print(output2.upper(), end = '')
        elif i.isdigit():
            print(int(i)+1, end='')
    print()

def decrypt_message():
    for j in message2:
        if j not in output_dex and not j.isdigit() and not j.isalpha():
            print(j, end = '')
        elif j in output_dex and j.islower():
            index3 = output_dex.index(j)
            c = index3
            output3 = input_dex[c]
            print(output3, end = '')
        elif j in caps:
            z = j.lower()
            index3 = output_dex.index(z)
            d = index3
            output4 = input_dex[d]
            print(output4.upper(), end = '')
        elif j.isdigit():
            print(int(j)-1, end='')
    print()

def encrypt_file():
    file_path = input("Enter the file path: ")
    output_file = input("Enter the output file path for encrypted text: ")

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            contents = file.read()
        print("File content loaded successfully!")

        encrypted_contents = ''
        for i in contents:
            if i not in input_dex and not i.isdigit() and not i.isalpha():
                encrypted_contents += i
            elif i in input_dex and i.islower():
                index1 = input_dex.index(i)
                a = index1
                output1 = output_dex[a]
                encrypted_contents += output1
            elif i in caps:
                x = i.lower()
                index2 = input_dex.index(x)
                b = index2
                output2 = output_dex[b]
                encrypted_contents += output2.upper()
            elif i.isdigit():
                f = (int(i)+1)
                encrypted_contents += str(f)

        with open(output_file, 'w', encoding='utf-8') as out_file:
            out_file.write(encrypted_contents)

        print(f"File encrypted successfully and saved to {output_file}")

    except FileNotFoundError:
        print("File not found, please try again")
    except Exception as e:
        print(f"ERROR: {e}")

def decrypt_file():
    file_path = input("Enter the file path: ")
    output_file = input("Enter the output file path for decrypted text: ")

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            contents = file.read()
        print("File content loaded successfully!")

        decrypted_contents = ''
        for j in contents:
            if j not in output_dex and not j.isdigit() and not j.isalpha():
                decrypted_contents += j
            elif j in output_dex and j.islower():
                index3 = output_dex.index(j)
                c = index3
                output3 = input_dex[c]
                decrypted_contents += output3
            elif j in caps:
                z = j.lower()
                index3 = output_dex.index(z)
                d = index3
                output4 = input_dex[d]
                decrypted_contents += output4.upper()
            elif j.isdigit():
                o = (int(j) - 1)
                decrypted_contents += str(o)

        with open(output_file, 'w', encoding='utf-8') as out_file:
            out_file.write(decrypted_contents)

        print(f"File decrypted successfully and saved to {output_file}")

    except FileNotFoundError:
        print("File not found, please try again")
    except Exception as e:
        print(f"ERROR: {e}")


while True:
    choice = input('Enter your choice: ')
    if not choice.isdigit() or int(choice) < 1 or int(choice) > 5:
        print('Invalid choice. Please try again.')
        continue

    if choice == '1':
        message1 = input('Enter your message: ')
        encrypt_message()

    elif choice == '2':
        message2 = input('Enter your message: ')
        decrypt_message()

    elif choice == '3':
        encrypt_file()

    elif choice == '4':
        decrypt_file()

    elif choice == '5':
        print("Goodbye!")
        break

