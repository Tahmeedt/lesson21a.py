def countdown(n):
    print("Entering function, n =", n)

    if n == 0:
        print("Reached 0 => Stop recursion")
        return
    
    countdown(n-1)
    print("Exiting function, n =", n)


print("Program started\n")

countdown(5)

print("\nProgram finished")