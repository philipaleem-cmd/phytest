def spam():
    global eggs
    eggs = 'spam'# This is the global vriable. 

def bacon():
    eggs = 'bacon' #This is a local variable.

def ham():
    print(eggs)

eggs = 'global'
spam()
print(eggs)