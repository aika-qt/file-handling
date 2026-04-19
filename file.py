
note = input("Enter a short note/message: ")

with open("notes.txt", "w") as f:
    f.write(note)

print("\n Message saved to notes.txt")


print("\n Reading file content:")
try:
    with open("notes.txt", "r") as f:
        content = f.read()
    print(content)
except FileNotFoundError:
    print(" Error: notes.txt not found.")


another_note = input("\nEnter another note to append: ")

with open("notes.txt", "a") as f:
    f.write("\n" + another_note)

print("\n New note appended.")


print("\n Updated file content:")
try:
    with open("notes.txt", "r") as f:
        updated_content = f.read()
    print(updated_content)
except FileNotFoundError:
    print("❌ Error: notes.txt not found.")