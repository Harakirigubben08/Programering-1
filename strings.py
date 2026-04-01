atö = input("vad vill du ha översatt?")

vokaler = ("aeiouyåäö")
längd = len(atö)

for i in range(längd):
    x = atö[i]
    if x.lower() in vokaler:
        print (x, end="")
    else:
        print(x+"o"+x, end="")



