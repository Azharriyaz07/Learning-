with open("practice.set", "w")as f:
    f.write("hi everyone\nwe are learning file i/o\n")
    f.write("using java \ni like programming in java")

def check_for_word():
    word = "learning"
    with open ("practice.set", "r")as f:
        data = f.read()
        if (word in data):
            print(" found")
        else: 
            print(" not found")

check_for_word()