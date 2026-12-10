

#include <iostream>
#include <ctime>     
#include <string>
using namespace std;


class ATM {
private:
    string name;          
    string address;       
    string branch;        
    int accountNumber;    
    int pin;              
    int initialBalance;   
    int balance;          

public:
    ATM();                
    void welcomeScreen();
    void helpScreen();
    bool checkPin();
    void mainMenu();
    void showDetails();
    void deposit();
    void withdraw();
    void checkBalance();
    void pauseScreen();
};


ATM::ATM() {
    name = "Rakesh Kharva";
    address = "Mumbai";
    branch = "Andheri";
    accountNumber = 5678;
    pin = 12345;
    initialBalance = 60000;
    balance = 20000;
}


void ATM::pauseScreen() {
    system("pause");
}


void ATM::welcomeScreen() {
    time_t now = time(0);          
    char* dt = ctime(&now);        

    cout << "\n=========== WELCOME TO ATM ===========\n";
    cout << "\n          --------------------\n";
    cout << "     Current date : " << dt;
    cout << "          --------------------\n";
    cout << "======================================\n\n";
    cout << "  Press 1 and Then Press Enter to Access Your Account Via Pin Number\n";
    cout << "                         or\n";
    cout << "  Press 0 and press Enter to get Help.\n\n";
    cout << "Enter your choice: ";
}


void ATM::helpScreen() {
    system("cls");
    cout << "\n========== ATM ACCOUNT STATUS ==========\n\n";
    cout << "  You must have the correct pin number to access this account.\n";
    cout << "  See your bank representative for assistance during bank opening hours\n\n";
    cout << "  Thanks for your choice today!!\n\n";
    cout << "========================================\n\n";
    pauseScreen();
}


bool ATM::checkPin() {
    int enteredPin;

    system("cls");
    cout << "\n========== ATM ACCOUNT ACCESS ==========\n\n";
    cout << "Enter Your Acc Pin Access Number! [Only one attempt is allowed]\n\n";
    cout << "========================================\n";
    cin >> enteredPin;

    if (enteredPin == pin) {
        return true;     
    } else {
        return false;   
    }
}


void ATM::showDetails() {
    cout << "The Names of the Account Holders are : " << name << endl;
    cout << "\n     The Account Holders' address is : " << address << endl;
    cout << "\n     The Branch location is : " << branch << endl;
    cout << "\n     Account number : " << accountNumber << endl;
    cout << "\n----------------------------------------\n";
}


void ATM::deposit() {
    int amount;

    system("cls");
    cout << "\n======== ATM ACCOUNT DEPOSIT SYSTEM ========\n\n";
    showDetails();
    cout << "\n     Initial starting balance : Rs. " << initialBalance << endl;
    cout << "\n     Present available balance : Rs. " << balance << endl;
    cout << "\n     Enter the Amount to be Deposited Rs. ";
    cin >> amount;

    if (amount > 0) {
        balance = balance + amount;
        cout << "\n     Your new available Balanced Amount is Rs. " << balance << endl;
        cout << "\n                 Thank You!\n\n";
    } else {
        cout << "\n     Invalid amount!\n\n";
    }
    pauseScreen();
}


void ATM::withdraw() {
    int amount;

    system("cls");
    cout << "\n========= ATM ACCOUNT WITHDRAWAL =========\n\n";
    showDetails();
    cout << "\n     Present available balance : Rs. " << balance << endl;
    cout << "\n     Enter the Amount to Withdraw Rs. ";
    cin >> amount;

    if (amount <= 0) {
        cout << "\n     Invalid amount!\n\n";
    } else if (amount > balance) {
        
        cout << "\n     Insufficient Available Balance in your account.\n";
        cout << "\n                  Sorry !!\n\n";
    } else {
        balance = balance - amount;
        cout << "\n     Please collect your cash.\n";
        cout << "\n     Your new available Balanced Amount is Rs. " << balance << endl;
        cout << "\n                 Thank You!\n\n";
    }
    pauseScreen();
}


void ATM::checkBalance() {
    system("cls");
    cout << "\n========== ATM BALANCE INQUIRY ==========\n\n";
    showDetails();
    cout << "\n     Your present available balance is Rs. " << balance << endl << endl;
    pauseScreen();
}

void ATM::mainMenu() {
    int choice;

    do {
        system("cls");
        cout << "\n============ ATM Main Menu Screen ============\n\n";
        cout << "        Enter [1] To  Deposit Cash\n";
        cout << "        Enter [2] To Withdraw Cash\n";
        cout << "        Enter [3] To Balance Inquiry\n";
        cout << "        Enter [0] to Exit ATM\n\n";
        cout << "   PLEASE ENTER A SELECTION AND PRESS RETURN KEY: ";
        cin >> choice;

        if (choice == 1) {
            deposit();
        } else if (choice == 2) {
            withdraw();
        } else if (choice == 3) {
            checkBalance();
        } else if (choice == 0) {
            cout << "\nThank you for using our ATM. Goodbye!\n";
        } else {
            cout << "\nWrong choice, try again!\n";
            pauseScreen();
        }
    } while (choice != 0);
}

int main() {
    ATM atm;       
    int choice;

    atm.welcomeScreen();
    cin >> choice;

    if (choice == 1) {
        if (atm.checkPin()) {
            atm.mainMenu();    
        } else {
        
            system("cls");
            cout << "\n================ THANK YOU ================\n\n";
            cout << "You had made your attempt which failed!!! No More attempts allowed!! Sorry!!\n\n";
            cout << "===========================================\n\n";
            system("pause");
        }
    } else if (choice == 0) {
        atm.helpScreen();
    } else {
        cout << "\nInvalid choice!\n";
    }

    return 0;
}