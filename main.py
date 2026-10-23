# =========================================================================
# Python Programming PBL - 1
# Submitted to: Mr. HN Verma
# =========================================================================
# Team members:
# Keshav Ratn Jha (013) <|> Krishna Saxena (011) <|> Vivek S. Rajawat (021)
# =========================================================================
# Project Name: Menu Based ATM System
# 
# Project Description: A program for an ATM with a Menu based interface,
#                      allowing the user to efficiently navigate through
#                      the interface without having any coding experience
#
# Language used to make the program: Python (.py) <|> Version: 3.11
# Code Editor used: Visual Studio Code (VS-Code)
# =========================================================================
# File Authors + Credits:
#
# 1 - main.py ------------------------------- Keshav Ratn Jha (013)
# 2 - Approved-Signed-Synopsis.pdf ---------- Krishna Saxena (011)
# 3 - MB-ATM-System-Presentation.pptx ------- Keshav Ratn Jha
#                                     |------ Krishna Saxena
#                                     |------ Vivek S. Rajawat (021)
# 4 - [README] requirements.txt ------------- Keshav Ratn Jha
# =========================================================================


from colorama import Fore, Back, Style, init
import random as r
import time
import os

init(autoreset=True)
username_ = ""

banner_mainMenu = '''
╔╦╗  ╔═╗  ╔╗╔  ╦ ╦    ╔╗   ╔═╗  ╔═╗  ╔═╗  ╔╦╗    ╔═╗  ╔╦╗  ╔╦╗    ╔═╗  ╦ ╦  ╔═╗  ╔╦╗  ╔═╗  ╔╦╗
║║║  ║╣   ║║║  ║ ║    ╠╩╗  ╠═╣  ╚═╗  ║╣    ║║    ╠═╣   ║   ║║║    ╚═╗  ╚╦╝  ╚═╗   ║   ║╣   ║║║
╩ ╩  ╚═╝  ╝╚╝  ╚═╝    ╚═╝  ╩ ╩  ╚═╝  ╚═╝  ═╩╝    ╩ ╩   ╩   ╩ ╩    ╚═╝   ╩   ╚═╝   ╩   ╚═╝  ╩ ╩'''

prog_description = f'''
A program which makes ATM banking simpler for everyone by using an easy 
to use and understandable menu-based Graphical User Interface (GUI) which 
consists of a list of options which user can select according to his/her needs

▐——{Back.LIGHTGREEN_EX} {Fore.BLACK}Program Features:{Fore.LIGHTGREEN_EX} {Back.RESET}————————————————————————————————————————————————▐
▐                                                                     ▐
▐   <1> Login to Account                                              ▐
▐   <2> View Your Bank Profile                                        ▐
▐   <3> Deposit Cash                                                  ▐
▐   <4> Withdraw Cash                                                 ▐
▐   <5> View Bank Balance                                             ▐
▐   <6> Enable/Disable Bank Features                                  ▐
▐   <7> View Debit Cards                                              ▐
▐   <8> Send Money Online                                             ▐
▐_____________________________________________________________________▐'''

credits_ = "★ Author: Keshav Ratn Jha (013)"

dob_d = r.randint(1,31)
dob_m = ["January", "Febuary", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
dob_mChoice = r.choice(dob_m)
dob_y = [2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014]
dob_yFinal = r.choice(dob_y)
b_cusID = r.randint(120357445, 195745958)
b_balance = r.randint(10000,75000)
cc_amount = r.randint(0,2)
if cc_amount == 0:
    card_cc = f"{Fore.RED}★ No cards found for user {Style.BRIGHT}{username_}{Style.RESET_ALL}!"
elif cc_amount == 1:
    card_cc = f"""
Cards available: {Fore.CYAN}{cc_amount}{Fore.RESET} ===============================================

★ Card number: {Fore.GREEN + Style.BRIGHT}{r.randint(2635,8573)} {r.randint(5674, 6570)} {r.randint(4345, 7451)} {r.randint(3456,8643)}{Fore.RESET + Style.RESET_ALL}
★ Cardholder name: {Fore.GREEN + Style.BRIGHT}{username_}{Fore.RESET + Style.RESET_ALL}
★ Card CVV/CVC: {Fore.RED}{Style.BRIGHT}{r.randint(185,493)}{Fore.RESET + Style.RESET_ALL}
★ Exp. Date: {Fore.GREEN + Style.BRIGHT}8 June 2033{Fore.RESET + Style.RESET_ALL}
"""
elif cc_amount == 2:
    card_cc = f"""
Card {Fore.CYAN}1{Fore.RESET} ===============================================

★ Card number: {Fore.GREEN + Style.BRIGHT}{r.randint(2635,8573)} {r.randint(5674, 6570)} {r.randint(4345, 7451)} {r.randint(3456,8643)}{Fore.RESET + Style.RESET_ALL}
★ Cardholder name: {Fore.GREEN + Style.BRIGHT}{username_}{Fore.RESET + Style.RESET_ALL}
★ Card CVV/CVC: {Fore.RED}{Style.BRIGHT}{r.randint(185-493)}{Fore.RESET + Style.RESET_ALL}
★ Exp. Date: {Fore.GREEN + Style.BRIGHT}8 June 2033{Fore.RESET + Style.RESET_ALL}

Card {Fore.CYAN}2{Fore.RESET} ===============================================

★ Card number: {Fore.GREEN + Style.BRIGHT}{r.randint(2635,8573)} {r.randint(5674, 6570)} {r.randint(4345, 7451)} {r.randint(3456,8643)}{Fore.RESET + Style.RESET_ALL}
★ Cardholder name: {Fore.GREEN + Style.BRIGHT}{username_}{Fore.RESET + Style.RESET_ALL}
★ Card CVV/CVC: {Fore.RED}{Style.BRIGHT}{r.randint(185-493)}{Fore.RESET + Style.RESET_ALL}
★ Exp. Date: {Fore.GREEN + Style.BRIGHT}25 April 2030{Fore.RESET + Style.RESET_ALL}
"""

status_on = "ON"
status_off = "OFF"
NBstatus = status_on
IBstatus = status_off
OPstatus = status_on


def displayMenu(x):
    dm = 1
    while dm == 1:
        try:
            if x == 1:
                print(Fore.GREEN + Style.BRIGHT + banner_mainMenu)
                print(Fore.LIGHTGREEN_EX + prog_description)
                print()
                print(Fore.RED + Style.BRIGHT + credits_)
            else:
                pass
            mainMenu = f"""
▐——————————————————————{Back.WHITE} {Fore.BLACK + "★ ⸺   Main Menu ⸺  ★ "}{Fore.WHITE} {Back.RESET}—————————————————————————▐
▐                                                                      ▐
▐   <1> View Bank Profile                                              ▐
▐   <2> Send Money Online                                              ▐
▐   <3> Deposit Cash                                                   ▐
▐   <4> Withdraw Cash                                                  ▐
▐   <5> View Bank Balance                                              ▐
▐   <6> Enable/Disable Bank Features                                   ▐
▐   <7> View Debit Cards                                               ▐
▐______________________________________________________________________▐"""
            print(mainMenu)
            dm = 0
            print()
            print(Fore.LIGHTBLACK_EX + Style.NORMAL + "➤  Enter Your Choice: ", end="")
            user_menuChoice = int(input())
            if user_menuChoice == 1:
                v_bankProfile()
            elif user_menuChoice == 2:
                s_money()
            elif user_menuChoice == 3:
                deposit()
            elif user_menuChoice == 4:
                withdraw()
            elif user_menuChoice == 5:
                v_bb()
            elif user_menuChoice == 6:
                ed_feature()
            elif user_menuChoice == 7:
                v_debitcards()
        except KeyboardInterrupt:
            print(Fore.RED + "Program interrupted by User")
        except ArithmeticError:
            print(Fore.RED + f"Internal calculation error!")
        except IndentationError:
            print(Fore.RED + "Internal indentation error!")

def v_bankProfile():
    bankMenu = f"""
——————————————————————————————————————————————————————————————————————
 {Back.LIGHTMAGENTA_EX}  {Fore.BLACK}Hello {username_}, This is your profile:{Fore.RESET}  {Back.RESET}

★ Username: {Fore.RED + Style.BRIGHT}@{Fore.RESET}{Fore.GREEN + Style.BRIGHT}{username_}{Fore.RESET + Style.RESET_ALL}

★ Date Of Birth: {Fore.GREEN + Style.BRIGHT}{dob_d}/{dob_mChoice}/{dob_yFinal}{Fore.RESET + Style.RESET_ALL}
★ Bank Balance: {Fore.GREEN}Rs. (₹) {Style.BRIGHT}{b_balance}{Fore.RESET + Style.RESET_ALL}
★ Cards Issued: {Fore.GREEN + Style.BRIGHT}{cc_amount}{Fore.RESET + Style.RESET_ALL}

★ Features ====================== ★

★ Net Banking: {NBstatus}
★ Online Payments: {OPstatus}
★ International Banking: {IBstatus}
______________________________________________________________________"""
    print(bankMenu)
    print()
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + "➤  Go back to Main Menu? ", end="")
    print(Fore.LIGHTRED_EX + Style.DIM + "[Y/N]? = ", end="")
    userchoice01_ = input().upper()
    if userchoice01_ == "Y":
        os.system("cls")
        displayMenu(1)
    elif userchoice01_ == "N":
        print(Fore.RED + Style.NORMAL + f"★ Got it! Exiting the program & logging out as {username_}...")
        for i in range(16):
            time.sleep(0.02)
    else:
        print(Fore.RED + Style.NORMAL + f"★ Invalid Choice! Exiting the program...")
        for i in range(16):
            time.sleep(0.02)

def s_money():
    global b_balance
    sendMoneyUI = f"""
 {Back.LIGHTMAGENTA_EX} {Fore.BLACK} ★ Send Money Online (Online ATM Banking) ★ {Fore.RESET}  {Back.RESET}

★ Transfer to?
"""
    print(sendMoneyUI)
    print(f"{Fore.LIGHTBLACK_EX}➤  Enter UPI Number: ", end="")
    t_upiNum = int(input())
    sendMoneyUI2 = f"""
★ How much money do you want to transfer?
"""
    print(sendMoneyUI2)
    print(f"{Fore.LIGHTBLACK_EX}➤  Enter Amount: ", end="")
    t_amount = float(input())
    if t_amount > b_balance:
        print(f"{Fore.RED}★ Money did not go through, Insufficient Bank Balance! Avl Balance:{Fore.RESET} {Fore.GREEN + Style.BRIGHT}{b_balance}{Style.RESET_ALL + Fore.RESET}")
        time.sleep(5)
    else:
        b_balance = b_balance - t_amount
        print()
        print(f"{Fore.GREEN}★ Transaction Complete of Rs {Style.BRIGHT}{t_amount}{Style.RESET_ALL} to {Style.BRIGHT}{Fore.CYAN}{t_upiNum}{Fore.RESET}{Style.RESET_ALL}! Avl Balance: {Style.BRIGHT}{b_balance}{Style.RESET_ALL}")
        print()
        print(f"{Fore.LIGHTBLACK_EX}➤  Do you wish to make another transaction? ", end="")
        print(f"{Fore.LIGHTRED_EX + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
        another_t = input().upper()
        if another_t == "Y":
            for i in range(14):
                print("\033[F\033[2K", end="")
            s_money()
        elif another_t == "N":
            for i in range(13):
                print("\033[F\033[2K", end="")
            print(f"{Fore.GREEN}★ Got it! Thank you for banking with us! {Fore.RESET}{Fore.RED}[Exiting Program...]{Fore.RESET}", end="")
            time.sleep(4)
        else:
            for i in range(13):
                print("\033[F\033[2K", end="")
            print(f"{Fore.RED}★ Invalid choice! [Exiting Program...]{Fore.RESET}", end="")
            time.sleep(3)

def deposit():
    global b_balance
    depositMenu = f"""
 {Back.LIGHTMAGENTA_EX + Fore.BLACK} ★ Deposit Cash ★   {Back.RESET + Fore.RESET}
"""
    print(depositMenu)
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + "➤  Enter amount to be deposited: ", end="")
    amount_deposit = float(input())
    b_balance = b_balance + amount_deposit
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to main menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
    deposit_userchoice = input().upper()
    if deposit_userchoice == "Y":
        for i in range(18):
            print("\033[F\033[2K", end="")
        displayMenu(0)
    elif deposit_userchoice == "N":
        for i in range(4):
            print("\033[F\033[2K", end="")
        print(f"{Fore.GREEN}★ Got it! Thank you for banking with us! {Fore.RESET}{Fore.RED}[Exiting Program...]{Fore.RESET}", end="")
        time.sleep(4)
    else:
        for i in range(4):
            print("\033[F\033[2K", end="")
        print(f"{Fore.RED}★ Invalid choice! [Exiting Program...]{Fore.RESET}", end="")
        time.sleep(3)

def withdraw():
    global b_balance
    withdrawMenu = f"""
 {Back.LIGHTMAGENTA_EX + Fore.BLACK} ★ Withdraw Cash ★   {Back.RESET + Fore.RESET}
"""
    print(withdrawMenu)
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + "➤  How much money you want withdrawn?: ", end="")
    amount_withdraw = float(input())
    if amount_withdraw > b_balance:
        print()
        print(f"{Fore.RED}★ Amount to be Withdrawn is more than current Bank Balance! Avl Balance:{Fore.RESET} {Fore.GREEN + Style.BRIGHT}{b_balance}{Style.RESET_ALL + Fore.RESET}")
        time.sleep(5)
    elif amount_withdraw < 0:
        print()
        print(f"{Fore.RED}★ [ERROR] Withdraw amount can NOT be in negatives! Avl Balance:{Fore.RESET} {Fore.GREEN + Style.BRIGHT}{b_balance}{Style.RESET_ALL + Fore.RESET}")
        time.sleep(5)
    else:
        b_balance = b_balance - amount_withdraw
        print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to main menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
        withdraw_userchoice = input().upper()
        if withdraw_userchoice == "Y":
            for i in range(18):
                print("\033[F\033[2K", end="")
            displayMenu(0)
        elif withdraw_userchoice == "N":
            for i in range(4):
                print("\033[F\033[2K", end="")
            print(f"{Fore.GREEN}★ Got it! Thank you for banking with us! {Fore.RESET}{Fore.RED}[Exiting Program...]{Fore.RESET}", end="")
            time.sleep(4)
        else:
            for i in range(4):
                print("\033[F\033[2K", end="")
            print(f"{Fore.RED}★ Invalid choice! [Exiting Program...]{Fore.RESET}", end="")
            time.sleep(3)

def v_bb():
    global b_balance
    bbMenu = f"""
 {Back.LIGHTMAGENTA_EX + Fore.BLACK} ★ Your Bank Balance ★   {Back.RESET + Fore.RESET}
"""
    print(bbMenu)
    print(f"{Fore.GREEN}[SYSTEM] Your Account Balance: {Style.BRIGHT}{b_balance}{Style.RESET_ALL}")
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to main menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
    withdraw_userchoice = input().upper()
    if withdraw_userchoice == "Y":
        for i in range(18):
            print("\033[F\033[2K", end="")
        displayMenu(0)
    elif withdraw_userchoice == "N":
        for i in range(4):
            print("\033[F\033[2K", end="")
        print(f"{Fore.GREEN}★ Got it! Thank you for banking with us! {Fore.RESET}{Fore.RED}[Exiting Program...]{Fore.RESET}", end="")
        time.sleep(4)
    else:
        for i in range(4):
            print("\033[F\033[2K", end="")
        print(f"{Fore.RED}★ Invalid choice! [Exiting Program...]{Fore.RESET}", end="")
        time.sleep(3)

def ed_feature():
    global NBstatus
    global IBstatus
    global OPstatus
    global status_off
    global status_on
    edMenu = f"""
 {Back.LIGHTMAGENTA_EX + Fore.BLACK} ★ Enable/Disable Features ★   {Back.RESET + Fore.RESET}

★ 1 - NetBanking: {NBstatus}
★ 2 - International Banking: {IBstatus}
★ 3 - Online Payments: {OPstatus}
"""
    print(edMenu)
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Which feature would you like to change? {Fore.RED + Style.DIM}[Eg: 1]{Fore.RESET + Style.RESET_ALL} = ", end="")
    ed_featChoice = int(input())
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Change {ed_featChoice} to? {Fore.RED + Style.DIM}[Eg: ON/OFF]{Fore.RESET + Style.RESET_ALL} = ", end="")
    ed_statChoice = input().upper()
    def changeFunct(featureNo,status):
        global NBstatus
        global IBstatus
        global OPstatus
        global status_off
        global status_on
        if featureNo == 1:
            if status == "ON":
                NBstatus = status_on
                print(f"{Fore.GREEN}★ [Net Banking] status is now: {Style.BRIGHT}ON{Fore.RESET}")
                print()
                print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
                userchoice_status = input().upper()
                if userchoice_status == "Y":
                    os.system("cls")
                    displayMenu(1)
                elif userchoice_status == "N":
                    print(Fore.RED + "★ Exiting program...")
                    time.sleep(4)
                else:
                    print(Fore.RED + "★ Invalid Choice! Exiting...")
                    time.sleep(4)
            elif status == "OFF":
                NBstatus = status_off
                print(f"{Fore.GREEN}★ [Net Banking] status is now: {Fore.RED}OFF{Fore.RESET}")
                print()
                print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
                userchoice_status = input().upper()
                if userchoice_status == "Y":
                    os.system("cls")
                    displayMenu(1)
                elif userchoice_status == "N":
                    print(Fore.RED + "★ Exiting program...")
                    time.sleep(4)
                else:
                    print(Fore.RED + "★ Invalid Choice! Exiting...")
                    time.sleep(4)
            else:
                print(Fore.RED + "Invalid Status Choice!")
                time.sleep(3)
        elif featureNo == 2:
            if status == "ON":
                IBstatus = status_on
                print(f"{Fore.GREEN}★ [International Banking] status is now: {Style.BRIGHT}ON{Fore.RESET}")
                print()
                print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
                userchoice_status = input().upper()
                if userchoice_status == "Y":
                    os.system("cls")
                    displayMenu(1)
                elif userchoice_status == "N":
                    print(Fore.RED + "★ Exiting program...")
                    time.sleep(4)
                else:
                    print(Fore.RED + "★ Invalid Choice! Exiting...")
                    time.sleep(4)
            elif status == "OFF":
                IBstatus = status_off
                print(f"{Fore.GREEN}★ [International Banking] status is now: {Fore.RED}OFF{Fore.RESET}")
                print()
                print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
                userchoice_status = input().upper()
                if userchoice_status == "Y":
                    os.system("cls")
                    displayMenu(1)
                elif userchoice_status == "N":
                    print(Fore.RED + "★ Exiting program...")
                    time.sleep(4)
                else:
                    print(Fore.RED + "★ Invalid Choice! Exiting...")
                    time.sleep(4)
            else:
                print(Fore.RED + "Invalid Status Choice!")
                time.sleep(3)
        elif featureNo == 3:
            if status == "ON":
                OPstatus = status_on
                print(f"{Fore.GREEN}★ [Online Payments] status is now: {Style.BRIGHT}ON{Fore.RESET}")
                print()
                print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
                userchoice_status = input().upper()
                if userchoice_status == "Y":
                    os.system("cls")
                    displayMenu(1)
                elif userchoice_status == "N":
                    print(Fore.RED + "★ Exiting program...")
                    time.sleep(4)
                else:
                    print(Fore.RED + "★ Invalid Choice! Exiting...")
                    time.sleep(4)
            elif status == "OFF":
                OPstatus = status_off
                print(f"{Fore.GREEN}★ [Online Payments] status is now: {Fore.RED}OFF{Fore.RESET}")
                print()
                print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
                userchoice_status = input().upper()
                if userchoice_status == "Y":
                    os.system("cls")
                    displayMenu(1)
                elif userchoice_status == "N":
                    print(Fore.RED + "★ Exiting program...")
                    time.sleep(4)
                else:
                    print(Fore.RED + "★ Invalid Choice! Exiting...")
                    time.sleep(4)
            else:
                print(Fore.RED + "Invalid Status Choice!")
                time.sleep(3)
        else:
            print(Fore.RED + "Invalid Feature Number!")
            time.sleep(3)
    changeFunct(ed_featChoice, ed_statChoice)

def v_debitcards():
    global cc_amount
    global card_cc
    dc_menu = f"""
 {Back.LIGHTMAGENTA_EX + Fore.BLACK} ★ Your Debit Cards ★   {Back.RESET + Fore.RESET}
"""
    print(dc_menu)
    print(f"Issued Debit Cards on your Account: {Fore.CYAN + Style.BRIGHT}{cc_amount}{Style.RESET_ALL + Fore.RESET}")
    print()
    print(card_cc)
    print(Fore.LIGHTBLACK_EX + Style.NORMAL + f"➤  Go back to Main Menu? {Fore.RED + Style.DIM}[Y/N]{Fore.RESET + Style.RESET_ALL} = ", end="")
    userchoice_statussss = input().upper()
    if userchoice_statussss == "Y":
        os.system("cls")
        displayMenu(1)
    elif userchoice_statussss == "N":
        print(Fore.RED + "★ Exiting program...")
        time.sleep(4)
    else:
        print(Fore.RED + "★ Invalid Choice! Exiting...")
        time.sleep(4)

print(Fore.GREEN + Style.BRIGHT + banner_mainMenu)
print(Fore.LIGHTGREEN_EX + prog_description)
print()
print(Fore.RED + Style.BRIGHT + credits_)
print()
print()
print(Fore.BLACK + Back.LIGHTMAGENTA_EX + " ★ ⸺  Log In to your Account ⸺  ★ ")
print()
print(Fore.LIGHTBLACK_EX + Style.NORMAL + "➤  Enter your Username ", end="")
print(Fore.LIGHTRED_EX + Style.DIM + "(eg: ARPIT82): ", end="")
username_ = input().upper()

print("\033[F\033[2K", end="")
# \033[F  - goes to starting of previous line
# \033[2K - clears the entire line

print(Fore.LIGHTBLACK_EX + Style.NORMAL + "➤  Enter capcha ", end="")
c11 = r.randint(2,5)
c12 = r.randint(1,3)
c13 = r.randint(3,5)
c_result = c11 + c12 + c13
print(Fore.LIGHTRED_EX + Style.DIM + f"[{c11} + {c12} + {c13}]{Style.RESET_ALL + Fore.RESET} = ", end="")
user_capchaAns = int(input())

if user_capchaAns == c_result:
    print("\033[F\033[2K", end="")
    print("\033[F\033[2K", end="")
    print("\033[F\033[2K", end="")
    print("\033[F\033[2K", end="")
    print(Fore.GREEN + Style.NORMAL + f"★ Capcha verified! Logged in successfully as {Style.BRIGHT + username_}!")
    for i in range(0,101):
        print(Fore.GREEN + f"★ Loading menu... [Progress: {i}%]", end="\r", flush=True)
        time.sleep(0.150)
    print()
    print("\033[F\033[2K", end="")
    print("\033[F\033[2K", end="")
    print("\033[F\033[2K", end="")
    displayMenu(0)
else:
    print(Fore.RED + "Incorrect Capcha! Exiting...")
    time.sleep(2)