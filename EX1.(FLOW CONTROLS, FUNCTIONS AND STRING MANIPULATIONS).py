def reverse_string(text):
    return text[::-1]
def count_words(text):
    words=text.split()
    return len(words)
print("Flow controls, functions and string manipulation")
input_text=input("Enter a sentence:")
if input_text.startswith("kavi"):   
    print("Greeting:kavi")
elif input_text.startswith("Goodbye"):
    print("Parting: Goodbye!")
else:
    print("custom text:input_text")
reverse_text=reverse_string(input_text)
print("reveresed word:", reverse_text)
count_text=count_words(input_text)
print("word_count:",count_text)
    
