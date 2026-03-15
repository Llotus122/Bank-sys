login_user = ""

# ================= MENIURI =================
def menu_bank():
    print("\n=== BANK ===")
    print("1 --> Creaza cont")
    print("2 --> Exit")

def menu():
    print("\n=== BANK SYSTEM ===")
    print("1 --> Depune bani")
    print("2 --> Retrage bani")
    print("3 --> Vezi sold")
    print("4 --> Istoric tranzactii")
    print("5 --> Exit")

def menu_transactions():
    print("\n=== TRANSACTIONS ===")
    print("1 --> Afiseaza tranzactii deposit")
    print("2 --> Afiseaza tranzactii exchange")
    print("3 --> Total exchange")
    print("4 --> Total deposit")
    print("5 --> EXIT")

def signin_menu():
    print("\n=== SIGN-IN ===")
    print("1 --> Username")
    print("2 --> Password")
    print("3 --> DONE")
    print("4 --> EXIT")

def login_menu():
    print("\n=== LOG-IN ===")
    print("1 --> Username")
    print("2 --> Password")
    print("3 --> DONE")
    print("4 --> EXIT")

# ================= CREARE CONT =================
def signin():
    username = ""
    password = ""

    while True:
        signin_menu()
        op1 = int(input("Choose an option: "))

        if op1 == 1:
            username = input("User: ")
        elif op1 == 2:
            password = input("Password: ")
        elif op1 == 3:
            if username != "" and password != "":
                with open("bank_user.txt", "a") as f:
                    f.write(f"{username},{password}\n")
                print("Success!")
                break
            else:
                print("Error: Fill both spaces!")
        elif op1 == 4:
            print("Goodbye!")
            break
        else:
            print("Invalid option!")

# ================= LOGIN =================
def login():
    global login_user
    u_login = ""
    p_login = ""

    while True:
        login_menu()
        op2 = int(input("Choose an option: "))

        if op2 == 1:
            u_login = input("User: ")
        elif op2 == 2:
            p_login = input("Password: ")
        elif op2 == 3:
            if u_login == "" or p_login == "":
                print("Error: Fill both spaces!")
                continue

            found = False
            f = open("bank_user.txt", "r")
            for line in f:
                user_f, pass_f = line.strip().split(",")
                if u_login == user_f and p_login == pass_f:
                    found = True
                    break
            f.close()

            if found:
                print("Successfully logged-in!")
                login_user = u_login
                break
            else:
                print("Invalid username or password!")
        elif op2 == 4:
            print("Goodbye!")
            break
        else:
            print("Invalid option!")

# ================= TRANZACTII =================
def save_transactions(filename, transactions):
    f = open(filename, "w")
    for t in transactions:
        f.write(t + "\n")
    f.close()

def count_transactions(filename):
    f = open(filename, "r")
    total = 0
    for line in f:
        if line.strip():
            total += 1
    f.close()
    return total

def money_work():
    tranzactii_deposit = []
    tranzactii_exchange = []
    sold = 0

    while True:
        menu()
        op3 = int(input("Choose an option: "))

        if op3 == 1:
            suma = int(input("Enter amount to deposit: "))
            sold += suma
            tranzactii_deposit.append(f"Deposit: {login_user} - {suma}")
            save_transactions("tranzactii_deposit.txt", tranzactii_deposit)
        elif op3 == 2:
            suma = int(input("Enter amount to exchange: "))
            if suma > sold:
                print("Not enough funds!")
                continue
            sold -= suma
            tranzactii_exchange.append(f"Exchange: {login_user} - {suma}")
            save_transactions("tranzactii_exchange.txt", tranzactii_exchange)
        elif op3 == 3:
            print(f"Sold: {sold}")
        elif op3 == 4:
            while True:
                menu_transactions()
                op_m = int(input("Choose an option: "))

                if op_m == 1:
                    for t in tranzactii_deposit:
                        print(t)
                elif op_m == 2:
                    for t in tranzactii_exchange:
                        print(t)
                elif op_m == 3:
                    total = count_transactions("tranzactii_exchange.txt")
                    print(f"Total number of exchange transactions: {total}")
                elif op_m == 4:
                    total = count_transactions("tranzactii_deposit.txt")
                    print(f"Total number of deposit transactions: {total}")
                elif op_m == 5:
                    break
                else:
                    print("Invalid option.")
        elif op3 == 5:
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

# ================= SISTEM PRINCIPAL =================
def bank():
    while True:
        menu_bank()
        op_i = int(input("Choose an option: "))

        if op_i == 1:
            signin()
            login()
            print(f"Welcome, {login_user}!")
            money_work()
        elif op_i == 2:
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

# ================= START =================
bank()